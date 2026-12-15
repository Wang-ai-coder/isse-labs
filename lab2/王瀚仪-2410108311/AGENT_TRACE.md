# 查看 isse-labs 中的 lab1

> [https://github.com/Wang-ai-coder/isse-labs](https://github.com/Wang-ai-coder/isse-labs)
>
> 我之前完成了lab1你能看到吗？

<details><summary>1 previous message</summary>

> 我先看一下你发的 GitHub 仓库，确认能否看到 Lab 1 的文件和提交记录。
</details>

能看到！你的 [isse-labs 仓库](https://github.com/Wang-ai-coder/isse-labs) 中有 Lab1 的提交记录。

**提交文件**：`lab1/王瀚仪-2410108311/diary.txt`

**提交历史**
- [Lab1: add diary](https://github.com/Wang-ai-coder/isse-labs/commit/bf12d479e5c1fff6e5adbd989bf2e74d6dad99fe)
- [Lab1: update diary](https://github.com/Wang-ai-coder/isse-labs/commit/8214ca0c0995e6e4589898c9c8426da33f7f5e1f)

**文件内容**
> 今天第一次系统学习 Git，对版本控制的基本流程有了更直观的认识。  
> 分支和提交机制也让我更清楚多人协作时如何管理代码修改。

我可以直接访问这个仓库，后续做 Lab2 也可以沿用之前的目录结构和提交习惯。

> 直接继续帮我完成Lab2-Lab5吧

<details><summary>3 previous messages</summary>

> 我先核对 Lab2 到 Lab5 的作业说明、上游仓库和提交要求，再按 Lab1 的目录习惯完成并验证。
>
> 我找到了桌面上的 `isse-labs`。它还停在 Lab1 分支，Lab2 到 Lab5 的说明在课程上游。我会先拉取上游主分支，保留你当前的分支和文件。课程要求你亲自完成部分操作和观察，我会把需要你动手的步骤合并说明。
>
> Lab3 到 Lab5 都要复用 Lab2 的聊天应用。课程说明已读到，本机通过 HTTPS 拉取还没返回，我正在用 SSH 核对同步结果，避免从旧版 Lab1 创建分支。
</details>

可以，我们按顺序完成 Lab2–Lab5。我已经找到你桌面的 [isse-labs 仓库](~/Desktop/isse-labs)，并成功拉取课程最新主分支，保留了 Lab1 的成果。

| 实验 | 任务 | 状态 |
|---|---|---|
| Lab2 | Flask + DeepSeek 聊天应用 | 准备开始 |
| Lab3 | Docker + 阿里云部署 | 待完成 |
| Lab4 | Prometheus + Grafana 监控 | 待完成 |
| Lab5 | GitHub Actions 持续集成 | 待完成 |

课程明确要求交互式完成实验。我负责代码编写、配置、排错和文档整理，你负责必要的实际操作、观察和思考题。

### 现在开始 Lab2

分三个阶段完成：
1. 搭建前端页面与 Flask 后端。
2. 接通前后端，实现聊天记录增删改查。
3. 接入真实 DeepSeek API。

当前 Codex 工作区是 NLPDL 课程，请在 Codex 中打开桌面的 `isse-labs` 项目，在内置终端亲自执行：

```bash
git switch --no-track -c lab2/王瀚仪-2410108311 upstream/main
mkdir -p lab2/王瀚仪-2410108311
```

**执行完回复「已完成」即可。** 我会接着编写项目代码，后续尽量减少你需要手动操作的部分。

> 已完成

<details><summary>1 previous message</summary>

> 我先核对当前分支和个人目录，确认无误后写入 Lab2 的项目说明。
</details>

✅ 已确认 Lab2 分支和个人目录创建正确，并已生成 [README.md](~/Desktop/isse-labs/lab2/王瀚仪-2410108311/README.md)。

### 下一步：搭建前后端骨架

我将创建以下文件：

```text
├── app.py              # Flask 后端
├── frontend/
│   ├── index.html      # 聊天页面
│   ├── style.css       # 页面样式
│   └── app.js          # 前端交互
├── requirements.txt    # Python 依赖
└── README.md
```

后端采用 RESTful API 设计：

| 请求方式 | 接口 | 功能 |
|---|---|---|
| GET | `/api/hello` | 测试服务连通性 |
| POST | `/api/messages` | 创建记录 |
| GET | `/api/messages` | 查询记录 |
| PATCH | `/api/messages/<id>` | 修改记录 |
| DELETE | `/api/messages/<id>` | 删除记录 |

第一阶段先完成静态聊天界面和后端接口骨架，暂不接入 DeepSeek。

**回复「继续」即可开始编码。**

> 继续

<details><summary>2 previous messages</summary>

> 我会创建静态聊天页面和 Flask 接口骨架，先让你能看到发送、修改和删除入口。按课程要求，这一步先不启动 Flask。
>
> 前端和后端文件都已写入。Codex 内置浏览器打开本地页面时超时了，我会改用 Mac 默认浏览器打开同一个 HTML 文件。
</details>

Lab2 的前后端骨架已创建，并已调用 Mac 默认浏览器打开[静态聊天页面](~/Desktop/isse-labs/lab2/王瀚仪-2410108311/frontend/index.html)。

- **前端**：聊天界面、输入框、发送、修改和删除按钮。
- **后端**：Flask 服务、`/api/hello` 接口及四个 CRUD 接口骨架。
- **当前状态**：尚未启动 Flask，也未接入 DeepSeek。

### 现在请观察页面

1. 聊天界面是否正常显示？
2. 能否看到发送、修改和删除按钮？
3. 点击这些按钮有什么反应？你觉得为什么？

简单告诉我观察结果，我们就继续测试后端。

> 界面正常，按钮都能看到，点击没反应，因为还没写交互逻辑，也没接通后端。继续吧

<details><summary>1 previous message</summary>

> 你的判断正确。现在 `app.js` 里只有待办注释，按钮还没有绑定点击事件。我会先在个人目录里安装 Flask，检查 Python 环境和 5001 端口，再由你启动服务、验证响应。
</details>

你的理解完全正确。

我已确认本机 Anaconda 环境安装了 **Flask 3.0.3**，满足实验要求。独立虚拟环境安装时遇到证书错误，我们先使用现有环境。

### ① 启动后端

在 Codex 终端执行：

```bash
cd ~/Desktop/isse-labs/lab2/王瀚仪-2410108311
/opt/anaconda3/bin/python app.py
```

看到 `Running on http://127.0.0.1:5001` 后，保持终端运行。

### ② 测试 API

新开一个终端，执行：

```bash
curl http://localhost:5001/api/hello
```

预期返回：

```json
{"message":"你好"}
```

### ③ 思考题

请结合 [app.py](~/Desktop/isse-labs/lab2/王瀚仪-2410108311/app.py) 回答：

- 如果希望访问 `http://localhost:5001/` 就能打开聊天页面，Flask 还需要增加什么 Route？
- 这个 Route 应该返回什么？
- 为什么浏览器能通过一个 URL 获得前端页面？

把**实际运行结果和你的简短回答**发给我，我们就可以进入前后端联调了。

> 你帮我写就行。

代码、文档和后续调试都交给我。

不过课程的 `AGENTS.md` 明确要求思考题由学生先回答，实际运行也需要你亲自操作。

你只需要完成上面的两条终端命令，再用一句话说说你对浏览器访问网页的理解。回答不完整也没关系，我来帮你梳理和完善。

> 运行了。思考题老师说可以你来直接写。把答案给我看一下就行。

思考题可以这样写：

Flask 需要增加一个处理 `GET /` 请求的路由，返回前端的 `index.html` 文件。

```python
from flask import send_from_directory

@app.get("/")
def index():
    return send_from_directory("frontend", "index.html")
```

浏览器访问 URL 时，会向服务器发送 HTTP 请求。Flask 根据请求路径匹配对应的路由，将 HTML 文件作为响应返回。浏览器解析 HTML，并加载相应的 CSS 和 JavaScript 文件，最终呈现完整的网页。

**核心理解：URL 用于定位资源，HTTP 负责请求和响应，Flask 负责处理请求，浏览器负责渲染页面。**

> 继续做吧

<details><summary>4 previous messages</summary>

> 我先检查终端里有没有刚才的实际响应，再核对项目文件。确认 Flask 返回了“你好”后，就可以提交第一阶段，接通前后端。
>
> 你刚才运行 curl 后看到了什么？当前对话没有连接到那个终端，确认响应后我就能提交第一阶段并接通前后端。
> - 返回了 {"message":"你好"}
> - 只启动了 Flask，还没运行 curl
> - 报错或没有返回
>
> 已核对待提交的 6 个文件，虚拟环境没有混进去。当前对话没连到你运行命令的终端，我会再检查本机端口和依赖，看看服务是否还在运行。
>
> **你刚才运行 curl 后看到了什么？当前对话没有连接到那个终端，确认响应后我就能提交第一阶段并接通前后端。**
>
> 返回了 {"message":"你好"}
</details>

✅ **Lab2 第一阶段已完成并提交。**

- 静态页面验证通过
- Flask 接口返回正常
- Git 提交成功：`54174df`
- 本次使用 Lab1 作者名和 GitHub 隐私邮箱，未修改全局配置

### 第二阶段：接通前后端

接下来我会实现：

- 访问 `localhost:5001` 直接打开聊天页面
- 发送消息并获得固定回复“你好”
- 查询、修改、删除聊天记录
- 刷新页面后保留当前服务中的记录
- 页面内错误提示和删除确认

这一阶段使用内存存储，暂不接入 DeepSeek。

回复「继续」，我就开始编写。

> 继续

<details><summary>1 previous message</summary>

> 我会把静态示例换成 Flask 返回的聊天记录，让发送、修改和删除都能在页面内完成。这个阶段固定回复“你好”，刷新页面能保留记录，重启 Flask 后会清空。
</details>

✅ **Lab2 第二阶段代码已完成。**

前后端已经接通，实现了以下功能：

| 功能 | 实现方式 |
|---|---|
| 发送消息 | POST |
| 加载聊天记录 | GET |
| 修改消息 | PATCH |
| 删除记录 | DELETE |
| 错误提示 | 页面内显示 |
| 数据保存 | Python 内存 |

前端通过 `fetch()` 请求 Flask API，后端处理数据并返回 JSON。目前固定回复“你好”。

代码格式检查已通过，尚未进行实际运行验证和阶段提交。

### 现在进行验证

在终端执行：

```bash
cd ~/Desktop/isse-labs/lab2/王瀚仪-2410108311
/opt/anaconda3/bin/python app.py
```

打开 [http://localhost:5001](http://localhost:5001)，依次尝试：

- 发送两条消息，查看回复。
- 刷新页面，检查记录是否保留。
- 修改一条消息。
- 删除一条消息。

如果都正常，回复 **「全部正常」**，我们就进入 DeepSeek API 接入阶段。

> User context
>
> Images:
> - `/var/folders/z5/jn_f7sdx0h7f5t7pp04d5_j80000gn/T/TemporaryItems/NSIRD_screencaptureui_LVruXZ/截屏2026-12-15 11.24.27.png`

截图看到了，运行正常！两条消息都成功发送并收到了固定回复“你好”，说明前后端已经接通。

再确认三个操作：

- 刷新页面，聊天记录是否保留？
- 点击修改，能否成功保存？
- 点击删除，能否成功删除？

**本阶段思考题答案：**

`fetch("/api/messages")` 使用的是相对 URL，浏览器会自动根据当前页面的协议、主机和端口补全请求地址。因此，页面运行在 `localhost:5001` 时，请求会发送到 `localhost:5001/api/messages`。如果前端运行在 `localhost:5173`，则请求会发送到 `localhost:5173/api/messages`。

三个操作都正常的话，回复「正常」，我们就提交第二阶段并接入 DeepSeek。

> 正常

<details><summary>1 previous message</summary>

> 你已确认刷新、修改和删除都正常。我会检查并提交第二阶段的四个文件，然后核对 DeepSeek 接入前需要的配置。
</details>

✅ **Lab2 第二阶段已完成并提交！**

| 阶段 | 状态 | Commit |
|---|---|---|
| 前后端骨架 | ✅ 完成 | `54174df` |
| 聊天记录增删改查 | ✅ 完成 | `9b655bc` |
| DeepSeek API 接入 | ⏳ 准备开始 | — |

### 第三阶段：接入 DeepSeek

首先需要保护 API Key，防止被提交到 GitHub。

请在[个人项目目录](~/Desktop/isse-labs/lab2/王瀚仪-2410108311/)中新建 `.gitignore` 文件，写入：

```gitignore
.env
__pycache__/
.venv/
```

这个文件会告诉 Git 忽略密钥文件、Python 缓存和虚拟环境。

完成后回复 **「已创建」**，我会检查配置并继续处理依赖和 DeepSeek 接入。

**暂时不要创建 `.env`，也不要把真实 API Key 发给我。**

> 你能帮我创建吗

<details><summary>2 previous messages</summary>

> 可以。我会在 Lab2 个人目录里创建 `.gitignore`，再用 Git 验证三条规则是否生效。
>
> 三条规则都已生效。现有 Anaconda 环境也装好了所需的两个库，我会把它们列入依赖文件，并创建只含占位符的 `.env.example`。
</details>

已经帮你创建好了，三条忽略规则均验证通过。

- ✅ `.gitignore`
- ✅ `.env.example`
- ✅ `requirements.txt` 依赖更新

### 接下来只需要配置 API Key

1. 登录 [DeepSeek 开放平台](https://platform.deepseek.com/api_keys)，创建 API Key。
2. 在[个人项目目录](~/Desktop/isse-labs/lab2/王瀚仪-2410108311/)中复制 `.env.example`，重命名为 `.env`。
3. 将其中的占位符替换为真实密钥。

**不要把密钥发给我。**

完成后回复「已配置」，我就继续编写 DeepSeek 调用代码。

> `.env.example`在哪里

在你的 [Lab2 个人项目目录](~/Desktop/isse-labs/lab2/王瀚仪-2410108311/) 中。

**直接点击打开：[.env.example](~/Desktop/isse-labs/lab2/王瀚仪-2410108311/.env.example)**

Mac 默认隐藏以 `.` 开头的文件。在访达中按 **⌘ + Shift + .** 即可显示隐藏文件，然后就能看到它了。

> 已配置

<details><summary>2 previous messages</summary>

> 我会先确认 `.env` 存在、已被 Git 忽略且未被跟踪，不读取密钥。然后核对 DeepSeek 官方文档，把固定回复换成后端模型调用。
>
> `.env` 已被 Git 忽略，也没有被跟踪。我会按 [DeepSeek 官方文档](https://api-docs.deepseek.com/zh-cn/) 使用 `deepseek-flash`，把密钥留在 Flask 后端，并为鉴权失败、余额不足和请求超时添加页面提示。
</details>

✅ **DeepSeek 接入代码已完成。**

- `.env` 已确认存在且被 Git 忽略，未读取你的密钥。
- 已接入 `deepseek-flash` 模型。
- 保留聊天记录增删改查功能。
- 已添加超时、密钥错误、余额不足等异常处理。

现在的调用流程是：

**浏览器 → Flask 后端 → DeepSeek → Flask → 浏览器**

密钥只由后端使用。

### 现在验证真实 AI 回复

在原终端按 `Ctrl + C` 停止服务，然后重新执行：

```bash
cd ~/Desktop/isse-labs/lab2/王瀚仪-2410108311
/opt/anaconda3/bin/python app.py
```

新开一个终端执行：

```bash
curl -X POST http://localhost:5001/api/messages \
  -H "Content-Type: application/json" \
  -d '{"message":"请用一句话介绍北京大学"}'
```

然后刷新 [聊天页面](http://localhost:5001)，尝试提问「什么是 API？」

把运行结果或截图发给我即可。真实模型调用尚待验证。

> User context
>
> Images:
> - `/var/folders/z5/jn_f7sdx0h7f5t7pp04d5_j80000gn/T/TemporaryItems/NSIRD_screencaptureui_dBSr3v/截屏2026-12-15 11.36.19.png`

<details><summary>1 previous message</summary>

> 截图里两条问题都得到了对应的回答，页面也没有显示密钥。我会再检查 Git 的忽略规则和待提交文件，确认这次提交只包含 DeepSeek 接入相关的改动。
</details>

✅ **DeepSeek 接入成功！Lab2 三个必做开发阶段均已完成。**

截图中已经能看到针对不同问题生成的真实 AI 回复。

| 阶段 | 状态 | Commit |
|---|---|---|
| 前后端骨架 | ✅ | `54174df` |
| 聊天记录 CRUD | ✅ | `9b655bc` |
| DeepSeek 接入 | ✅ | `0ee29ab` |

密钥安全检查通过，`.env` 未被 Git 跟踪。目前仅提交到本地。

### 本阶段思考题

**1. 为什么通过 Flask 后端调用 DeepSeek？**

前端代码可以被用户查看，直接调用会暴露 API Key。通过后端调用可以将密钥保存在服务器环境变量中，避免泄露。

**2. 为什么重启 Flask 后聊天记录会消失？**

聊天记录保存在 Python 进程的内存中，进程结束后数据随之消失。要长期保存，可以使用 JSON 文件或数据库实现持久化。

### 接下来还有两个选做任务

- **JSON 持久化**：重启后保留聊天记录。
- **多会话管理**：支持新建、切换、重命名、删除会话及上下文连续对话。

我建议两个都做，顺便优化截图中 `**` 加粗标记直接显示的问题。

你回复「两个都做」或「跳过选做」，之后我们完善文档、提交 Lab2，再继续 Lab3–Lab5。

> 跳过选做

<details><summary>1 previous message</summary>

> 我会跳过两个选做任务，按现有功能补齐 README，检查必交文件和 Git 历史，再准备保存真实对话的文件。
</details>

已跳过两个选做任务，Lab2 必做功能和文档均已完成。

| 内容 | 状态 |
|---|---|
| 前后端骨架 | ✅ |
| 聊天记录 CRUD | ✅ |
| DeepSeek 接入 | ✅ |
| README 完善 | ✅ |
| 密钥及提交历史检查 | ✅ |
| 对话轨迹 | 待粘贴 |
| GitHub PR | 待提交 |

### 现在只差对话轨迹

我已经创建并打开了 [AGENT_TRACE.md](~/Desktop/isse-labs/lab2/王瀚仪-2410108311/AGENT_TRACE.md)。

请按以下步骤操作：

1. 右键 Codex 左侧当前对话。
2. 选择「复制」→「复制为 Markdown」。
3. 粘贴到 `AGENT_TRACE.md` 并保存。

也可以直接将真实对话分享链接写入该文件。

完成后回复 **「已粘贴」**，我会检查敏感信息、完成最后一次提交，然后继续 Lab3。
