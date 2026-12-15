# 小栈 · 容器部署

应用沿用 Lab2 的聊天页面和 Flask API。浏览器从同一个服务加载页面、样式和脚本，并通过 /api/messages 创建、查看、修改和删除问答。新问题由后端发送给 DeepSeek。

## 构建镜像

- GitHub 分支为 `lab3/2410108311-wanghanyi`。
- 构建上下文为 `/lab3/2410108311-wanghanyi/`，Dockerfile 位于该目录根部。
- 基础镜像为 `python:3.12-slim`。先安装 requirements.txt 中的依赖，再复制应用和前端。只有依赖清单、app.py 和三个前端文件会作为应用文件复制进镜像。
- 不在构建参数或镜像中保存密钥。仅在 ECI 容器启动时设置环境变量 `DEEPSEEK_API_KEY`。

## 运行与验证

Gunicorn 以非 root 用户运行，监听 `0.0.0.0:5001`，从 app.py 加载 Flask 对象 app。单个工作进程使用四个线程共享内存记录。进程重启后记录清空。

访问首页 `/` 检查前端加载，访问 `/api/hello` 检查 Flask 响应。这两项检查不调用模型。发送问题才会使用 DeepSeek 服务。
