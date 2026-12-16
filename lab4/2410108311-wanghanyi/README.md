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

## 复现流量实验

本项目沿用 Lab 2、Lab 3 的小栈聊天应用。CHAT_MODE=real 时后端通过 DeepSeek 回答问题，实验使用 monitor.sh 启动的 mock 服务。project_adapter.py 在发送前检查 /api/status，只有明确返回 mock 且关闭外部调用才继续。它把延迟和错误参数传给聊天接口，并检查 HTTP 201、消息编号和非空回复。simulate_traffic.py 沿用课程调度逻辑。

确认 Prometheus 的 chat-app 目标为 UP 后，在本目录依次运行以下命令。若要保留原始结果，请换用新的输出文件名。

```sh
.venv/bin/python simulate_traffic.py --base-url http://127.0.0.1:5001 --output results/first-run.json
.venv/bin/python simulate_traffic.py --base-url http://127.0.0.1:5001 --scenario slow --slow-delay 1 --output results/changed-run.json
```

每阶段计划发送 30 秒，最多并发 6 个请求，发完后等待在途请求结束。第一轮按顺序运行基线、突发、慢回复、错误和恢复，目标分别为每秒 1、4、2、1、1 次。除慢回复外延迟为 0.1 秒，错误阶段每 3 次模拟一次失败。第二轮单独复测慢回复，把延迟从 3 秒缩短到 1 秒。Grafana 的时间范围可按结果文件中首个 started_at 和最后一个 ended_at 向两端各扩展 10 秒。重新运行会生成新的样本，导入仪表盘不会恢复历史数据。

## 实测结果

以下时间为 2026 年 12 月 15 日北京时间，JSON 使用 UTC。表中速率和耗时是用仪表盘查询按 1 秒步长取各阶段结束前最后一个样本，在途峰值取阶段内最大采样值。

| 场景 | 时间 | 成功 / 失败 / 跳过 | 成功速率（次/秒） | 在途峰值 | 平均耗时（秒） |
| --- | --- | --- | ---: | ---: | ---: |
| 基线 | 23:16:45–23:17:15 | 30 / 0 / 0 | 0.96 | 0 | 0.105 |
| 突发 | 23:17:15–23:17:45 | 120 / 0 / 0 | 3.82 | 0 | 0.105 |
| 慢回复 | 23:17:45–23:18:18 | 52 / 0 / 8 | 1.71 | 6 | 3.004 |
| 错误 | 23:18:18–23:18:48 | 20 / 10 / 0 | 0.71 | 4 | 0.205 |
| 恢复 | 23:18:48–23:19:18 | 30 / 0 / 0 | 1.00 | 0 | 0.105 |
| 慢回复复测 | 23:19:43–23:20:14 | 60 / 0 / 0 | 2.00 | 2 | 1.004 |

两轮均无网络错误和非预期结果。首次慢回复达到并发上限，调度器跳过 8 次发送。缩短延迟后，全部 60 次均发出并成功。客户端两轮慢回复平均用时分别为 3.036 秒和 1.036 秒，包含网络等额外开销。

短请求约 0.1 秒即可完成，2 秒一次的采样可能刚好都落在空闲时刻。阶段切换时最近一次采样也可能来自上一阶段，例如错误阶段开头仍显示 4 个在途请求。30 秒窗口让突发阶段的完成速率逐步升高，失败速率在错误阶段末约为每秒 0.32 次，到恢复阶段末回落至零。

## 监控截图

[Prometheus 采集目标](screenshots/prometheus-targets.png) 显示 chat-app 为 UP。以下两张 Grafana 截图使用同一时间范围，覆盖第一轮全部五个阶段。

![成功和失败请求的完成速率、在途请求数](screenshots/grafana-dashboard.png)

![平均处理耗时](screenshots/grafana-duration.png)
