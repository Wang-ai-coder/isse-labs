# 小栈 · 容器部署

应用沿用 Lab2 的聊天页面和 Flask API。浏览器从同一个服务加载页面、样式和脚本，并通过 /api/messages 创建、查看、修改和删除问答。新问题由后端发送给 DeepSeek。

## 构建镜像

- GitHub 分支为 `lab3/2410108311-wanghanyi`。
- 构建上下文为 `/lab3/2410108311-wanghanyi/`，Dockerfile 位于该目录根部。
- 基础镜像为 `python:3.12-slim`。先安装 requirements.txt 中的依赖，再复制应用和前端。只有依赖清单、app.py 和三个前端文件会作为应用文件复制进镜像。
- 不在构建参数或镜像中保存密钥。仅在 ECI 容器启动时设置环境变量 `DEEPSEEK_API_KEY`。

## ACR 构建记录

在华北 2（北京）的 ACR 个人版创建私有仓库 `wang-ai-coder-isse/lab3-chat`，绑定 GitHub 个人仓库 `Wang-ai-coder/isse-labs`。启用海外机器构建，保留缓存，关闭代码变更自动构建。

本次从提交 `6112b98` 手动触发构建，ACR 显示成功。ECI 的「我的镜像」中可以选择版本 `lab3-6112b98`。同地域 VPC 镜像地址为

```text
crpi-4i0gr53gyyqjzxfn-vpc.cn-beijing.personal.cr.aliyuncs.com/wang-ai-coder-isse/lab3-chat:lab3-6112b98
```

修改代码后，先将本地提交推送到上述 GitHub 分支，再更新镜像标签并手动构建。仅修改文档无需重建。

## 运行与验证

Gunicorn 以非 root 用户运行，监听 `0.0.0.0:5001`，从 app.py 加载 Flask 对象 app。单个工作进程使用四个线程共享内存记录。进程重启后记录清空。

访问首页 `/` 检查前端加载，访问 `/api/hello` 检查 Flask 响应。这两项检查不调用模型。发送问题才会使用 DeepSeek 服务。

### ECI 公网验证（2026-12-15）

部署在华北 2（北京）可用区 G，使用按量付费的经济型容器组，规格为 0.25 vCPU、512 MiB 内存。容器使用上面的私有镜像，保留默认启动命令。弹性公网 IP 的带宽峰值为 5 Mbps，按实际流量计费。

验证时通过 `http://60.205.220.254:5001/` 访问应用。浏览器经弹性公网 IP 连接容器的 TCP 5001 端口，Gunicorn 将请求交给 Flask。释放公网地址后该链接不再代表本应用。

| 公网请求 | 实测结果 |
| --- | --- |
| GET /、/frontend/style.css、/frontend/app.js | 均返回 200，响应内容与本地文件逐字节一致 |
| GET /api/hello | 返回 200，message 为“你好” |
| GET /api/messages | 返回 200，响应为 JSON 数组 |

浏览器在公网页面发送“请用一句话介绍北京大学”后，页面显示了针对问题的回复。两张原图分别记录了[北京 ECI 实例运行状态](screenshots/eci-created.png)和[公网地址及问答结果](screenshots/public-page.png)。

### 使用限制和清理

本次短时演示使用 HTTP，聊天内容不加密。聊天接口没有鉴权，知道地址的人可以读取或修改记录，也可能消耗后端模型额度。仅使用非敏感测试内容。重复实例应及时释放。提交 PR 后删除演示容器组，逐项核对本次实验的弹性公网 IP 是否已释放，并停用实验专用密钥。
