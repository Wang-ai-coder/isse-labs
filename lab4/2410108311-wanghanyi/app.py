import os
from time import sleep
from itertools import count
from threading import Lock

import requests
from dotenv import load_dotenv
from flask import Flask, jsonify, request

from metrics import expose, measure_chat

MODE = os.getenv("CHAT_MODE", "mock")
if MODE not in ("real", "mock"):
    raise ValueError("CHAT_MODE must be mock or real")
if MODE == "real":
    load_dotenv()

app = Flask(__name__, static_folder="frontend", static_url_path="/frontend")
app.json.ensure_ascii = False

app.add_url_rule("/metrics", view_func=expose)

if MODE == "mock":
    @app.get("/api/status")
    def status():
        return jsonify(mode=MODE, external_model_calls=False)


messages = {}
ids = count(1)
lock = Lock()


@app.get("/")
def index():
    return app.send_static_file("index.html")


@app.get("/api/hello")
def hello():
    return jsonify(message="你好")


def read_message():
    data = request.get_json(silent=True)
    value = data.get("message") if isinstance(data, dict) else None
    return value.strip() if isinstance(value, str) else ""


@app.post("/api/messages")
@measure_chat
def create_message():
    message = read_message()
    if not message:
        return jsonify(error="message 必须是非空字符串"), 400
    if MODE == "mock":
        data = request.get_json()
        delay = data.get("delay_seconds", 0.1)
        fail = data.get("force_error", False)
        if type(delay) not in (float, int) or not 0 <= delay <= 10:
            return jsonify(error="模拟延迟应在 0 到 10 秒之间"), 400
        if not isinstance(fail, bool):
            return jsonify(error="force_error 必须为布尔值"), 400
        sleep(delay)
        if fail:
            return jsonify(error="模拟聊天失败"), 503
        return save_record(message, "你好，这是本地模拟回复。")
    return real_chat(message)


def real_chat(message):
    key = (os.getenv("DEEPSEEK_API_KEY") or "").strip()
    if not key or key == "your_api_key_here":
        return jsonify(error="请先在后端配置 DeepSeek API Key"), 503

    # 等待模型时不持有锁，其他请求仍可读取和修改历史记录。
    try:
        response = requests.post(
            "https://api.deepseek.com/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json={
                "model": "deepseek-flash",
                "messages": [{"role": "user", "content": message}],
                "stream": False,
            },
            timeout=(5, 90),
            allow_redirects=False,
        )
    except requests.Timeout:
        return jsonify(error="DeepSeek 响应超时，请稍后重试"), 504
    except (requests.RequestException, UnicodeError):
        return jsonify(error="无法连接 DeepSeek，请检查网络和后端配置"), 502

    if response.status_code != 200:
        errors = {
            401: "DeepSeek 鉴权失败，请检查后端密钥",
            402: "DeepSeek 账户余额不足",
            429: "请求过于频繁，请稍后重试",
        }
        detail = errors.get(response.status_code, "DeepSeek 请求失败，请稍后重试")
        return jsonify(error=detail), 429 if response.status_code == 429 else 502

    try:
        reply = response.json()["choices"][0]["message"]["content"]
    except (ValueError, KeyError, IndexError, TypeError):
        return jsonify(error="DeepSeek 返回的数据格式异常"), 502
    if not isinstance(reply, str) or not reply.strip():
        return jsonify(error="DeepSeek 未返回有效回复，请重试"), 502

    return save_record(message, reply)


def save_record(message, reply):
    with lock:
        message_id = next(ids)
        record = {"id": message_id, "message": message, "reply": reply.strip()}
        messages[message_id] = record
        return jsonify(record), 201


@app.get("/api/messages")
def list_messages():
    with lock:
        return jsonify(list(messages.values()))


@app.patch("/api/messages/<int:message_id>")
def update_message(message_id):
    message = read_message()
    if not message:
        return jsonify(error="message 必须是非空字符串"), 400
    with lock:
        if message_id not in messages:
            return jsonify(error="找不到这条记录，请刷新页面"), 404
        messages[message_id]["message"] = message
        return jsonify(messages[message_id])


@app.delete("/api/messages/<int:message_id>")
def delete_message(message_id):
    with lock:
        if messages.pop(message_id, None) is None:
            return jsonify(error="找不到这条记录，请刷新页面"), 404
    return "", 204


@app.errorhandler(404)
def not_found(error):
    if request.path.startswith("/api/"):
        return jsonify(error="接口或记录不存在"), 404
    return error


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, threaded=True, use_reloader=False)
