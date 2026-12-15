# ISSE Lab3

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

> **已粘贴**

<details><summary>1 previous message</summary>

> 我会检查对话文件是否已保存，并扫描密钥和其他敏感信息。检查通过后，我会只提交这份文件，再核对 Lab2 分支的提交记录。
</details>

✅ **Lab2 本地全部完成！**

对话轨迹已检查并提交，共 477 行，未发现真实 API Key。所有必交文件齐全，工作目录干净。

| 提交内容 | Commit |
|---|---|
| 前后端骨架 | `54174df` |
| 聊天记录 CRUD | `9b655bc` |
| DeepSeek 接入 | `0ee29ab` |
| 项目文档 | `3c629d8` |
| 真实对话轨迹 | `8eaefc1` |

### 最后一步：提交 GitHub

- 目标仓库：[pku-software/isse-labs](https://github.com/pku-software/isse-labs)
- PR 标题：`[Lab2] 王瀚仪 2410108311`
- 当前状态：尚未推送，尚未创建 PR。

由于推送后代码和完整对话轨迹将公开，请确认是否提交。

**回复「提交并继续Lab3」即可。**

> **提交并继续Lab3**

<details><summary>5 previous messages</summary>

> 我会推送 Lab2 分支并向课程仓库创建 PR，核对 GitHub 上的文件清单后，再按 Lab3 的要求准备独立分支。
>
> Lab2 分支已推送到你的 Fork。GitHub 集成在课程仓库创建 PR 时返回了 403，我会改用浏览器里的 GitHub 登录会话提交。
>
> <details><summary>Called a tool</summary>
>
> MCP tool call
>
> cua_repl.js
>
> ```json
> {
>   "code": "await cua.getState()",
>   "title": "查找已登录 GitHub 的浏览器",
>   "timeout_ms": 50000
> }
> ```
>
> [已省略自动附加的工具说明、本机应用清单和诊断日志]
>
> </details>
>
> [Lab2 PR #298](https://github.com/pku-software/isse-labs/pull/298) 已正式提交，GitHub 显示 5 次提交、9 个文件。
>
> Lab3 要让“小栈”换台机器也能运行，并让其他设备能通过公网访问。Dockerfile 会写明 Python 环境、依赖、前端文件和启动命令。Docker 按这些说明构建出带版本的镜像，镜像启动后就是容器。更新代码后，需要重新构建并部署镜像。容器里由 Gunicorn 监听 5001 端口，把网页和 API 请求交给 Flask 处理，开发用的调试服务器不对外开放。
>
> 云端可以按需提供计算和网络资源。用 ECS 要自己维护整台服务器，课程选用的 ECI 则由平台负责启动容器。这样即使你的 Mac 关机，云端服务也能继续运行。运行期间可能持续计费。
>
> 我会先准备个人目录和 Dockerfile，再把代码推到 GitHub，让阿里云 ACR 构建并保存镜像。接着由你在 ECI 设置运行时密钥、确认费用并启动镜像，保留实例创建和公网访问两张截图。最后提交 PR，再由你删除计费实例。全程不用在 Mac 上安装 Docker。
>
> GitHub 已确认 PR #298 处于开放状态，提交版本和本地一致。你的 Fork 主分支还停在 Lab1，我会从它创建 `lab3/2410108311-wanghanyi`，再把新分支快进到课程最新版，不改远端 `main`。迁移只包含运行文件和配置模板，不复制密钥、虚拟环境或 Lab2 对话。
</details>

## ✅ Lab2 已正式提交

**[查看 GitHub PR #298](https://github.com/pku-software/isse-labs/pull/298)**

- 状态：Open，等待助教审核
- 5 次提交，9 个文件
- 已确认密钥未提交

## Lab3 已开始

实验主题是 **Docker 容器化与阿里云部署**。

我已经创建 [Lab3 个人目录](~/Desktop/isse-labs/lab3/2410108311-wanghanyi/)，并从 Lab2 迁移了应用代码。

| 任务 | 进度 |
|---|---|
| 创建个人分支及目录 | ✅ |
| 迁移 Lab2 应用 | ✅ |
| 编写 Dockerfile | 待开始 |
| ACR 云端构建镜像 | 待完成 |
| ECI 部署与公网访问 | 待完成 |
| 提交 PR、释放资源 | 待完成 |

### 接下来的改造计划

保留现有聊天功能和后端密钥读取方式，进行以下改造：

- `Dockerfile`：定义 Python 环境、依赖安装和启动命令。
- `.dockerignore`：排除密钥、缓存和虚拟环境。
- `requirements.txt`：增加 Gunicorn。
- `README.md`：记录云端部署方法。

最终通过 Gunicorn 在容器内监听 `5001` 端口，由 Flask 处理页面和 API 请求。

**你不需要安装 Docker。** 后续需要使用阿里云账号，ECI 可能产生少量费用，届时再确认。

回复「继续」，我就开始容器化改造。

> 什么&#x662F;**&#x20;Docker**？简要用大白话介绍Lab3的人物

### 1. Docker 是什么？

把 Docker 理解成一个**应用打包工具**。

假设你做了一道菜（Lab2 的聊天程序），想让别人也能做出一模一样的菜。

- **Dockerfile**：菜谱，说明需要什么材料、怎么制作。
- **镜像（Image）**：按照菜谱准备好的预制菜，包含程序和运行环境。
- **容器（Container）**：把预制菜加热后端上桌，相当于正在运行的程序。
- **Docker**：负责制作和运行这一整套东西的工具。

这样就能解决「明明在我的电脑上能运行，换台电脑却报错」的问题。

### 2. Lab3 的各个角色

| 角色 | 大白话解释 |
|---|---|
| GitHub | 存放代码的仓库 |
| Docker | 给程序和运行环境打包的工具 |
| Dockerfile | 打包说明书 |
| 镜像 | 打包好的程序和运行环境 |
| 容器 | 正在运行的镜像实例 |
| ACR | 阿里云负责制作和存放镜像的工厂及仓库 |
| ECI | 阿里云负责运行容器的地方 |
| Gunicorn | 接待用户请求的服务员 |
| Flask | 负责处理请求的厨师 |
| DeepSeek | 负责回答问题的 AI |
| 公网 IP | 别人找到你的网站的门牌号 |

### 3. Lab3 到底要干什么？

```text
Lab2 聊天程序
      ↓
上传 GitHub
      ↓
ACR 打包成镜像
      ↓
ECI 启动容器
      ↓
获得公网 IP
      ↓
其他人也能访问你的聊天网站
```

**Lab2 是让程序在自己的电脑上运行，Lab3 是让程序在云端运行。**

即使你把自己的 Mac 关机，只要云端实例还在运行，别人依然可以访问你的聊天网站。

> 怎么区分镜像和容器？

最简单的理解：**镜像是静态的，容器是镜像运行起来的实例。**

| 对比 | 镜像（Image） | 容器（Container） |
|---|---|---|
| 类比 | 微信安装包 | 正在运行的微信 |
| 状态 | 静态文件 | 可以启动、运行、停止 |
| 作用 | 保存程序及运行环境 | 实际执行程序 |
| 数量关系 | 一个镜像 | 可以创建多个容器 |
| Lab3 中 | ACR 构建和保存 | ECI 启动和运行 |

举个例子：

```text
          聊天程序镜像
         /     |     \
        ↓      ↓      ↓
      容器1   容器2   容器3
```

三个容器使用相同的代码和环境，但各自独立运行。删除其中一个容器，不会影响原来的镜像。

如果你学过面向对象编程，也可以这样记：

**镜像 ≈ 类（Class），容器 ≈ 对象（Instance）。**

> 对了，你再给我解释一下类和对象？

**类（Class）是模板，对象（Object）是根据模板创建出来的具体实例。**

### 1. 举个生活中的例子

假设我们定义一个「学生」类。

所有学生都有：
- **属性**：姓名、学号、年龄。
- **方法**：学习、吃饭、睡觉。

而张三、李四就是两个具体的学生对象。

| | 张三（对象1） | 李四（对象2） |
|---|---|---|
| 姓名 | 张三 | 李四 |
| 年龄 | 20 | 21 |
| 学号 | 001 | 002 |
| 行为 | 学习、吃饭 | 学习、吃饭 |

### 2. 用 Python 理解

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def study(self):
        print(f"{self.name}正在学习")
```

上面定义了一个**类**，接下来创建两个**对象**：

```python
a = Student("张三", 20)
b = Student("李四", 21)

a.study()  # 张三正在学习
b.study()  # 李四正在学习
```

其中：

- `Student`：类。
- `a`、`b`：分别指向两个对象。
- `__init__`：初始化对象的方法。
- `self`：当前对象自己。
- `name`、`age`：属性。
- `study()`：方法。

### 3. 和 Docker 联系起来

| 面向对象编程 | Docker |
|---|---|
| 类 | 镜像 |
| 对象 | 容器 |
| 实例化 | 根据镜像创建容器 |
| 一个类创建多个对象 | 一个镜像创建多个容器 |

**一句话记住：类规定了有什么、能做什么；对象则是具体的那一个。**

> 类和对象是从属关系吗

可以宽泛地理解为从属关系，但在编程中，更准确的说法是**实例关系（Instance of）**。

例如：

- 张三是学生类的一个实例。
- 李四是学生类的一个实例。
- 学生类可以创建多个学生对象。

需要注意区分三种关系：

| 关系 | 举例 | 专业术语 |
|---|---|---|
| 类与对象 | 张三是一个学生 | 实例关系（Instance of） |
| 类与类 | 大学生是一种学生 | 继承关系（Is-a） |
| 整体与部分 | 汽车拥有发动机 | 组合关系（Has-a） |

如果用数学来类比：

- **类 ≈ 集合**
- **对象 ≈ 集合中的元素**
- **子类 ≈ 子集**

所以可以近似理解为：

$$张三 \in 学生$$

$$大学生 \subseteq 学生$$

这也就是为什么一个类可以对应多个对象。

Copied conversation


> 继续做Lab3

<details><summary>2 previous messages</summary>

> 我会接着做 Lab3 的容器化改造，先核对桌面仓库的分支、应用代码和课程要求，再写 Dockerfile 并检查打包范围。
>
> “小栈”的前端已经用相对路径请求 Flask，迁到云端后不用改网址。聊天记录存在进程内存里，所以我会让 Gunicorn 只启动一个工作进程，让所有请求都能读到同一份记录。构建时只打包代码和依赖，密钥等容器启动时再由后端读取。
</details>

## Lab3 第一阶段：容器化改造完成 ✅

已经在 [Lab3 个人目录](~/Desktop/isse-labs/lab3/2410108311-wanghanyi/) 中完成代码改造。

- ✅ 编写 Dockerfile
- ✅ 添加 Gunicorn 依赖
- ✅ 排除密钥和不必要的文件
- ✅ 本地模拟测试 CRUD 通过
- ⏳ 等待 ACR 云端构建验证

### 一、看懂 Dockerfile

这是我刚刚写好的 [Dockerfile](~/Desktop/isse-labs/lab3/2410108311-wanghanyi/Dockerfile)：

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY app.py ./
COPY frontend/ ./frontend/
USER 10001:10001
EXPOSE 5001
CMD ["gunicorn", "--workers", "1", "--threads", "4", "--timeout", "120", "--bind", "0.0.0.0:5001", "app:app"]
```

用大白话逐行解释：

| 指令 | 作用 |
|---|---|
| `FROM` | 准备一个装好 Python 3.12 的精简环境 |
| `WORKDIR` | 进入容器里的 `/app` 文件夹 |
| `COPY requirements.txt` | 把依赖清单复制进去 |
| `RUN` | 安装清单中的 Python 库 |
| `COPY app.py` | 复制后端代码 |
| `COPY frontend/` | 复制前端网页 |
| `USER` | 使用普通用户运行，降低权限 |
| `EXPOSE` | 标明应用预期使用 5001 端口 |
| `CMD` | 容器启动时运行 Gunicorn |

其中 `app:app` 的第一个 `app` 指 `app.py` 文件，第二个指里面创建的 Flask 对象。

`.dockerignore` 则负责排除密钥、缓存、虚拟环境、聊天数据和对话轨迹。

### 二、构建和运行有什么区别？

- **构建阶段**：ACR 按照 Dockerfile 安装依赖、复制文件，制作镜像。
- **运行阶段**：ECI 根据镜像创建容器，执行 `CMD`，启动聊天服务。

构建过程中如果某一步出错，后面的步骤就不会执行。修复后需要重新构建，前面没有变化的步骤可能复用缓存，但不能保证断点续跑。

### 三、老师要求的两道思考题

**①** 为什么要先复制 `requirements.txt` 并安装依赖，再复制 `app.py` 和前端代码？结合平时修改代码的频率和 Docker 缓存机制想一想。

**②** 假设 Dockerfile 写了 `EXPOSE 5001`，浏览器访问的也是 5001，但 Gunicorn 实际监听的是 5002，会发生什么？只修改 `EXPOSE` 能解决吗？

简单说说你的理解即可。接下来我们就可以提交代码，进入 **阿里云 ACR 镜像构建** 环节。

> 你帮我完成思考题。

<details><summary>7 previous messages</summary>

> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
>
> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
>
> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
>
> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
>
> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
>
> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
>
> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
</details>

### 思考题一

**为什么先复制并安装依赖，再复制源码？**

因为在实际开发中，源代码的修改频率通常高于依赖文件。Docker 采用分层构建和缓存机制，将依赖安装放在前面，可以在仅修改源代码时复用之前的依赖安装缓存，减少重复安装，提高镜像构建效率。

### 思考题二

**Gunicorn 监听 5002，但浏览器访问 5001，会发生什么？只修改 EXPOSE 能解决吗？**

浏览器可能无法访问网页，因为 5001 端口没有对应的服务监听。`EXPOSE` 仅用于声明容器预期使用的端口，不会改变程序实际监听的端口。应将 Gunicorn 的监听端口修改为 5001，并确保网络配置与访问端口一致。

**简单记忆：**
- 第一题：利用缓存，避免重复安装。
- 第二题：`EXPOSE` 负责声明，Gunicorn 负责监听。

> 继续

<details><summary>1 previous message</summary>

> 我会核对 Lab3 的文件、密钥排除规则和远端分支，确认无误后提交容器化代码，再给你下一步的推送命令。
</details>

✅ **Lab3 容器化代码已完成本地提交。**

- Commit：`6112b98`
- 共 10 个文件
- 密钥安全检查通过
- 工作目录干净

### 下一步：推送到 GitHub

课程要求你亲自执行 Push。请在终端复制执行：

```bash
cd ~/Desktop/isse-labs
git push git@github.com:Wang-ai-coder/isse-labs.git lab3/2410108311-wanghanyi
```

执行完回复「已推送」，我会自动核验远端。

接下来就进入阿里云实验：

1. 创建 ACR 个人版镜像仓库。
2. 关联 GitHub，自动构建镜像。
3. 使用 ECI 部署聊天应用。
4. 通过公网访问并截图。

暂时不需要购买任何云服务。

> 已推送

<details><summary>1 previous message</summary>

> 我会核对 GitHub 上的 Lab3 分支是否指向 `6112b98`，再查阿里云官方说明，确认个人版镜像仓库的创建入口和配置。
</details>

✅ **推送成功！** 我已核验 GitHub 远端提交号 `6112b98`，与本地完全一致。

[查看你的 Lab3 代码](https://github.com/Wang-ai-coder/isse-labs/tree/lab3/2410108311-wanghanyi/lab3/2410108311-wanghanyi)

## 第二阶段：阿里云 ACR 构建镜像

现在要让阿里云读取你的 GitHub 代码，按照 Dockerfile 制作镜像。

### 第一步：创建 ACR 个人版实例

1. 打开 [阿里云容器镜像服务控制台](https://cr.console.aliyun.com/)。
2. 登录阿里云账号，完成个人实名认证。
3. 地域选择 **华北 2（北京）**。
4. 选择 **个人版**，点击创建个人版实例。

根据[阿里云官方说明](https://help.aliyun.com/zh/acr/user-guide/create-a-container-registry-personal-edition-instance)，个人版目前在公测限额内免费，每个账号限一个实例。

**不要购买企业版。** 如果已经有其他地域的个人版实例，先告诉我。

你可以直接把打开后的控制台页面截图发给我，我会根据实际界面一步步告诉你点哪里、填什么。

> 直接帮我做吧，非必要不要停下来

<details><summary>3 previous messages</summary>

> 我会直接检查阿里云登录状态和已有实例，尽量把 ACR 配置和构建做完。遇到必须由你登录、授权或确认费用的步骤，我再停下来。
>
> <details><summary>Called a tool</summary>
>
> MCP tool call
>
> cua_repl.js
>
> ```json
> {
>   "code": "await cua.getState()",
>   "timeout_ms": 90000,
>   "title": "查找已登录阿里云的浏览器窗口"
> }
> ```
>
> [已省略自动附加的工具说明、本机应用清单和诊断日志]
>
> </details>
>
> MCP server elicitation
>
> Status: completed
> Action: accept
</details>

我已在 Chrome 打开阿里云登录页面，目前需要你本人登录。

**请直接在浏览器完成登录，完成后回复「已登录」。**

后续配置我会尽量自动完成，只有必须本人授权、输入密钥或确认费用时才暂停。

> **已登录**

<details><summary>1 previous message</summary>

> 我会接着检查登录后的控制台，先找已有的 ACR 个人版实例，再配置 Lab3 的私有镜像仓库。
</details>

已确认阿里云登录成功，并已进入北京 ACR 个人版创建页面。

目前 Chrome 多次切换到其他网页，导致自动操作中断，尚未确认实例创建成功。

**请暂时保持阿里云控制台窗口在前台，不要切换标签页。** 回复「好了」后，我会继续自动操作。

> 好了

<details><summary>1 previous message</summary>

> 我先确认刚才的创建请求有没有生效，避免重复操作，然后继续配置私有镜像仓库。
</details>

已进入 ACR 个人版创建页面，地域已选好 **华北 2（北京）**。

现在需要你本人确认服务协议：

1. 勾选页面底部的两个复选框。
2. 点击「立即创建」。
3. 如果提示设置仓库密码，请自行设置并保存，不要发给我。

每个阿里云账号只能创建一个个人版实例。完成后回复「已创建」，我继续配置镜像仓库和自动构建。

> 已创建

<details><summary>1 previous message</summary>

> 我会核实北京个人版实例是否已就绪，再检查 GitHub 绑定状态，继续配置私有仓库和构建规则。
</details>

已完成以下操作：

- ✅ 确认北京 ACR 个人版运行正常
- ✅ 创建命名空间 `wang-ai-coder-isse`
- ✅ 填写私有镜像仓库 `lab3-chat`
- ✅ 配置海外机器构建

现在停在 **GitHub 授权页面**。阿里云请求访问你的公开和私有仓库，权限范围超过本次实验仓库，需要你本人决定是否授权。

如果接受，请点击 **Authorize AliyunDeveloper**，无需申请额外的组织权限。

完成后回复「已授权」，我继续配置并构建镜像。

> 找不到页面了

<details><summary>1 previous message</summary>

> 我先在 Chrome 里找刚才的 GitHub 授权页。要是标签页已经关了，我会从阿里云的代码源页面重新打开。
</details>

我已经找到了。刚才的授权页面出现了 404，我重新打开后，GitHub 要求验证身份。

现在页面显示 **密码重置邮件已发送**。如果是你刚才申请的，请前往邮箱完成密码重置并重新登录 GitHub。

不需要把密码或验证码发给我。完成后告诉我，我继续处理。

> 再帮我打开一下那个页面

<details><summary>1 previous message</summary>

> 我会重新打开 GitHub 的阿里云授权页，确认它显示在 Chrome 前台，不会替你点击授权。
</details>

已经重新打开了，而且页面显示 **「您已成功绑定 GitHub 帐号」**。🎉

不需要再次授权，接下来可以继续创建私有镜像仓库和构建镜像了。

> 继续吧。非必要不要停下。

<details><summary>3 previous messages</summary>

> 我会继续创建私有镜像仓库，核对分支和 Dockerfile 路径后启动构建，并跟进到有明确结果。
>
> 北京私有仓库 `wang-ai-coder-isse/lab3-chat` 已创建，镜像 `lab3-6112b98` 已进入构建队列。我会查看构建结果，同时核对下一步 ECI 的配置要求。
>
> ACR 已显示构建成功，ECI 也能选到对应镜像。我会先把构建结果写入 README。当前页面有可选的端口设置，我会预填 `5001/TCP`，不提交订单。这个设置会在创建时影响安全组，公网聊天接口没有登录限制，测试时请使用专用密钥。
</details>

## ✅ ACR 镜像构建成功

我已经完成以下操作：

- 创建北京地域私有镜像仓库。
- 关联 GitHub，配置并完成云端构建。
- 生成镜像 `lab3-6112b98`。
- 更新 README 并提交。
- 预填 ECI 部署配置。

| 配置 | 当前设置 |
|---|---|
| 地域 | 北京 |
| CPU | 0.25 vCPU |
| 内存 | 0.5 GiB |
| 端口 | 5001/TCP |
| 计算费用预估 | 约 0.035 元/小时，另计公网费用 |

### 现在需要你亲自填写密钥

我已经把光标放在 Chrome 的环境变量值输入框中。

1. 填入你的 DeepSeek API Key。
2. 点击「下一步：其他设置」。
3. 回复我「已填写」。

**不要发送密钥或包含密钥的截图。**

目前尚未创建计费实例。后续公网访问使用 HTTP，且聊天接口没有身份验证，实验结束后需要及时释放资源。

> 已填写

<details><summary>3 previous messages</summary>

> 我会确认页面是否已进入“其他设置”，只查看公网 IP 和计费选项，不展开密钥或提交订单。
>
> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
>
> Stream error
>
> Reconnecting... waiting for network
> Connection failed: error sending request
</details>

已经配置完成，目前停在阿里云的**确认订单**页面。

| 配置 | 当前设置 |
|---|---|
| 地域 | 华北 2（北京） |
| 镜像 | lab3-6112b98 |
| 规格 | 0.25 vCPU、0.5 GiB |
| 公网 IP | 自动创建 |
| 带宽峰值 | 5 Mbps |
| 计算费用 | 约 0.035 元/小时 |
| 公网费用 | 按实际流量另计 |

由于涉及实际扣费和服务协议，**请你本人核对价格后点击「确认订单」**。实例运行期间即使无人访问也可能产生费用。

创建成功后，把**实例创建成功的截图和公网 IP** 发给我，这是 Lab3 第一张必交截图。

我会继续验证公网访问、整理实验材料，并在实验结束后协助你检查资源释放情况。

> 我点击创建了。你继续弄吧

<details><summary>3 previous messages</summary>

> 我会先确认实例是否创建成功、有没有分配公网 IP，再检查首页和 `/api/hello`。这两项检查都不会调用 DeepSeek。
>
> **控制台显示两个同名实例都在运行，分别绑定了公网 IP，可能同时计费。** 请先截一张能看到实例名称、运行状态和公网 IP 的原始截图，作为第一张必交图。我会立即验证两个地址，确认可以保留哪一个。
>
> 两个地址都通过了验证。**请保留先创建的 60.205.220.254，截图后在阿里云控制台删除后创建的 47.94.133.239（实例 ID 末尾 6dte），核对释放它绑定的 EIP。** 课程要求本人删除，我不会代点。请在浏览器打开 http://60.205.220.254:5001/ ，用非敏感问题测试并截取含地址栏的原图。把两张原图发给我即可。
</details>

**Lab3 云端部署成功！** 🎉

我已实际验证公网访问，首页、CSS、JavaScript 和后端接口均正常，实验文档也已更新。

### ⚠️ 发现重复创建了两个实例

| 公网 IP | 状态 | 建议 |
|---|---|---|
| [60.205.220.254:5001](http://60.205.220.254:5001/) | 运行正常 | 保留 |
| 47.94.133.239 | 运行正常 | 删除重复实例并释放对应公网 IP |

两个实例都可能持续计费。

### 现在需要你提供两张必交截图

1. **ECI 控制台截图**：显示实例名称、运行状态和公网 IP。
2. **公网访问截图**：打开上面的保留地址，发送一条测试消息，截图包含地址栏和 AI 回复。

请勿输入敏感内容，当前公网聊天接口没有身份验证。

把两张截图发给我，我继续整理实验材料、完成提交，并协助核实资源释放。

> 我不会弄，你能帮我截图吗？

<details><summary>1 previous message</summary>

> 我先看看 Chrome 里现在显示哪个页面，帮你把截图需要的内容准备好。课程要求两张原图由你亲自拍，我会把你的操作尽量简化到按快捷键。
</details>

我已经帮你把两个截图页面都打开了。课程要求本人截图，你只需要按快捷键。

### 第一张：阿里云控制台

当前 Chrome 页面就是需要截的内容。

直接按 **⌘ Command + Shift + 3**。

### 第二张：公网聊天页面

1. 点击 Chrome 旁边的「小栈 · 本地聊天」标签页。
2. 输入「请用一句话介绍北京大学」并发送。
3. 等 AI 回复后，再按 **⌘ Command + Shift + 3**。

截图默认保存在 Mac 桌面。

**截好后直接回复「截好了」**，我会尝试从桌面找到这两张截图，检查、重命名并整理到实验目录，你不用手动整理。

另外，两个实例目前都在计费，截图完成后要尽快释放重复实例。

> User context
>
> Images:
> - `/var/folders/z5/jn_f7sdx0h7f5t7pp04d5_j80000gn/T/codex-clipboard-adfa79da-2089-4050-bf74-0f65c6e819ce.png`
> - `/var/folders/z5/jn_f7sdx0h7f5t7pp04d5_j80000gn/T/TemporaryItems/NSIRD_screencaptureui_MLm0gQ/截屏2026-12-15 14.12.37.png`

<details><summary>1 previous message</summary>

> 两张图都符合要求，能看清实例运行状态、公网地址和模型回复。我会按课程要求保存原图，核对文件完整性，再把验证结果写进 README。
</details>

✅ **两张截图均符合要求，已经保存并提交到本地仓库。**

- [ECI 实例截图](~/Desktop/isse-labs/lab3/2410108311-wanghanyi/screenshots/eci-created.png)
- [公网访问截图](~/Desktop/isse-labs/lab3/2410108311-wanghanyi/screenshots/public-page.png)
- [实验 README](~/Desktop/isse-labs/lab3/2410108311-wanghanyi/README.md)

### 现在只差对话轨迹

我已经打开 [AGENT_TRACE.md](~/Desktop/isse-labs/lab3/2410108311-wanghanyi/AGENT_TRACE.md)。

和 Lab2 一样，右键当前对话 → 复制为 Markdown → 粘贴到文件 → 保存。

完成后回复**「已粘贴」**。

⚠️ **两个云实例仍需清理。** 请先删除重复实例（ID 末尾 `6dte`），保留另一个至 PR 提交完成，避免额外费用和 API 额度消耗。
