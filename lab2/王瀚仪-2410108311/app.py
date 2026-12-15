from itertools import count
from threading import Lock

from flask import Flask, jsonify, request

app = Flask(__name__, static_folder="frontend", static_url_path="/frontend")
app.json.ensure_ascii = False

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
def create_message():
    message = read_message()
    if not message:
        return jsonify(error="message 必须是非空字符串"), 400
    with lock:
        message_id = next(ids)
        record = {"id": message_id, "message": message, "reply": "你好"}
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
    app.run(port=5001, debug=True)
