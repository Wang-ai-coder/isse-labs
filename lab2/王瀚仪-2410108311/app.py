from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False


@app.get("/api/hello")
def hello():
    return jsonify(message="你好")


@app.post("/api/messages")
def create_message():
    # TODO: 校验用户输入并创建一条问答记录。
    return jsonify(error="尚未实现创建记录"), 501


@app.get("/api/messages")
def list_messages():
    # TODO: 按创建顺序返回所有问答记录。
    return jsonify(error="尚未实现查询记录"), 501


@app.patch("/api/messages/<int:id>")
def update_message(id):
    # TODO: 根据 ID 查找记录并修改问题。
    return jsonify(error="尚未实现修改记录"), 501


@app.delete("/api/messages/<int:id>")
def delete_message(id):
    # TODO: 根据 ID 删除记录。
    return jsonify(error="尚未实现删除记录"), 501


if __name__ == "__main__":
    app.run(port=5001, debug=True)
