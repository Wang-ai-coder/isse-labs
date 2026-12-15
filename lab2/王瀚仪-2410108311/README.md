# 小栈 · AI 聊天应用

在浏览器中输入问题，点击「发送」即可获得 DeepSeek 的回复。前端使用 HTML、CSS 和 JavaScript，通过 fetch 调用同一台 Flask 服务。后端调用 deepseek-flash，每次只发送当前问题。

每条记录包含编号、问题和回复。点击「修改」可以编辑问题，原回复保持不变。点击「删除」并确认后会移除整条问答。记录保存在 Flask 进程的内存中，刷新页面可重新加载，重启服务后清空。应用不提供 JSON 持久化或多会话功能。

## 安装与配置

在本 README 所在目录打开终端。以下命令适用于 macOS 或 Linux，需安装 Python 3 和 pip。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
test -f .env || cp .env.example .env
```

首次配置时，在本机编辑 .env，将 DEEPSEEK_API_KEY 的占位值替换为自己的密钥。已有配置会保留。Flask 启动时读取密钥，修改后请重启。不要将密钥写入前端或提交到 Git。

## 启动与访问

在已激活虚拟环境的终端运行以下命令。

```bash
python app.py
```

保持终端运行，打开 [聊天页面](http://localhost:5001/)。按 Ctrl+C 停止服务。当前启用 Flask 调试模式，仅供本地开发使用。

## API 与测试

POST 和 PATCH 使用 JSON 请求体，message 必须是非空字符串。每条记录的 id 由服务端分配，message 是问题，reply 是模型回复。

| 方法 | 路径 | 成功响应 |
| --- | --- | --- |
| GET | /api/hello | 200，返回问候语，不调用模型 |
| POST | /api/messages | 201，返回新建的问答 |
| GET | /api/messages | 200，按创建顺序返回记录数组 |
| PATCH | /api/messages/{id} | 200，返回修改后的记录 |
| DELETE | /api/messages/{id} | 204，无响应正文 |

另开终端测试。POST 会实际调用模型，可能产生费用。只检查连通性时执行第一条命令即可。

```bash
base=http://localhost:5001/api
curl -i "$base/hello"
curl -i "$base/messages" -H 'Content-Type: application/json' \
  -d '{"message":"请用一句话介绍北京大学"}'
curl -i "$base/messages"
```

将下面的 1 换成刚才返回的 id，再修改和删除这条测试记录。

```bash
id=1
curl -i -X PATCH "$base/messages/$id" -H 'Content-Type: application/json' \
  -d '{"message":"请简要介绍北京大学"}'
curl -i -X DELETE "$base/messages/$id"
curl -i "$base/messages"
```

错误响应中的 error 字段说明原因。空消息返回 400，记录不存在返回 404。未配置密钥时发送消息返回 503。模型限流、请求失败或超时分别返回 429、502 或 504。
