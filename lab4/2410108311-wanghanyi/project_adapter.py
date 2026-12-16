"""课程调度器与小栈聊天 API 之间的适配。"""
import json
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

ADAPTER_READY = True


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def confirm_mock_mode(base_url: str, timeout: float) -> bool:
    opener = build_opener(ProxyHandler({}), NoRedirect())
    try:
        with opener.open(base_url + "/api/status", timeout=timeout) as response:
            data = json.loads(response.read(4096))
            return (response.status == 200 and isinstance(data, dict)
                    and data.get("mode") == "mock"
                    and data.get("external_model_calls") is False)
    except (OSError, ValueError):
        return False


def build_chat_request(base_url: str, message: str, delay_seconds: float,
                       force_error: bool) -> Request:
    payload = dict(message=message, delay_seconds=delay_seconds, force_error=force_error)
    return Request(base_url + "/api/messages", method="POST",
                   headers={"Content-Type": "application/json"},
                   data=json.dumps(payload).encode())


def response_is_success(status_code: int, body: bytes) -> bool:
    if status_code != 201:
        return False
    try:
        data = json.loads(body)
    except ValueError:
        return False
    return (isinstance(data, dict) and "error" not in data
            and type(data.get("id")) is int and isinstance(data.get("message"), str)
            and isinstance(data.get("reply"), str) and bool(data["reply"].strip()))
