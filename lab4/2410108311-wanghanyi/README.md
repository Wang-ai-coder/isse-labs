# 小栈本地监控

单进程、多线程的 Flask 程序保留原有问答记录增删改查。默认使用 mock 模式。POST /api/messages 接受 message 字符串，可选 delay_seconds（0 至 10 秒）和 force_error（布尔值）。模拟错误返回 503。GET /api/status 可确认模拟模式和外部模型调用已关闭。实验不使用真实密钥。

## 本机启动

在本目录分别用三个终端启动服务，使用 Ctrl+C 停止各自的进程。新环境先执行 `python3 -m venv .venv` 和 `.venv/bin/python -m pip install -r requirements.txt`。本次 Mac 使用 Anaconda Python 的 --system-site-packages 虚拟环境复用已安装依赖。

从 [Prometheus](https://prometheus.io/download/) 和 [Grafana OSS](https://grafana.com/grafana/download?platform=mac&edition=oss) 选择对应平台的压缩包，下载到 .tools/downloads 并核对 SHA-256。本机选用 macOS ARM64 的 Prometheus 3.13.7 和 Grafana 13.4.0。分别去掉压缩包顶层目录，解压到 .tools/prometheus 和 .tools/grafana。

| 命令 | 本地页面 | 数据与日志 |
| --- | --- | --- |
| `sh monitor.sh app` | [小栈](http://127.0.0.1:5001/) 和 [指标](http://127.0.0.1:5001/metrics) | .runtime/app/app.log |
| `sh monitor.sh prometheus` | [采集目标](http://127.0.0.1:19090/targets) | .runtime/prometheus |
| `sh monitor.sh grafana` | [仪表盘](http://127.0.0.1:3000/d/chat-lab4) | .runtime/grafana 下的 data、logs、plugins |

Prometheus 按 prometheus.yml 每 2 秒采集一次，超时为 1 秒。Grafana 启动时从 provisioning 自动加载数据源和仪表盘，浏览器可在本机匿名只读查看。手动导入 grafana-dashboard.json 时使用 UID 为 chat-prom 的 Prometheus 数据源，地址为 http://127.0.0.1:19090。

## 监控口径

只统计 POST /api/messages。第一张图按成功和错误分别显示过去 30 秒的平均完成速率。第二张图显示采集时刻仍在处理的请求数。第三张图用过去 30 秒的累计耗时增量除以完成次数增量，单位为秒，包含失败请求。没有完成请求时不填零。直方图的每个 bucket 统计耗时不超过其 le 上界的累计请求数。
