#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "$1" in
  app)
    export CHAT_MODE=mock
    mkdir -p .runtime/app
    exec .venv/bin/python app.py >>.runtime/app/app.log 2>&1 ;;
  prometheus)
    exec .tools/prometheus/prometheus --config.file=prometheus.yml --storage.tsdb.path=.runtime/prometheus --web.listen-address=127.0.0.1:19090 ;;
  grafana)
    base="$PWD/.runtime/grafana"
    export GF_PATHS_DATA="$base/data" GF_PATHS_LOGS="$base/logs" GF_PATHS_PLUGINS="$base/plugins"
    export CHAT_DASH_DIR="$base/dashboards" GF_PATHS_PROVISIONING="$PWD/provisioning"
    mkdir -p "$CHAT_DASH_DIR" "$GF_PATHS_DATA" "$GF_PATHS_LOGS" "$GF_PATHS_PLUGINS"
    mkdir -p provisioning/plugins provisioning/alerting
    cp grafana-dashboard.json "$CHAT_DASH_DIR/"
    export GF_SERVER_HTTP_ADDR=127.0.0.1 GF_SERVER_HTTP_PORT=3000
    export GF_AUTH_ANONYMOUS_ENABLED=true GF_AUTH_ANONYMOUS_ORG_ROLE=Viewer
    export GF_SECURITY_DISABLE_INITIAL_ADMIN_CREATION=true GF_ANALYTICS_REPORTING_ENABLED=false
    export GF_PLUGINS_PREINSTALL_DISABLED=true GF_ANALYTICS_CHECK_FOR_UPDATES=false
    exec .tools/grafana/bin/grafana server --homepath="$PWD/.tools/grafana" ;;
  *) echo "Usage: sh monitor.sh app|prometheus|grafana"; exit 1 ;;
esac
