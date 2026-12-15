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
