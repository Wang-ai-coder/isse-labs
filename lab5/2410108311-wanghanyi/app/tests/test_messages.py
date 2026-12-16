from itertools import count
from unittest.mock import Mock

import pytest

import app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("DEEPSEEK_API_KEY", "test-placeholder")
    monkeypatch.setattr(app, "messages", {})
    monkeypatch.setattr(app, "ids", count(1))
    response = Mock(status_code=200)
    response.json.return_value = {"choices": [{"message": {"content": "固定回复"}}]}
    post = Mock(return_value=response)
    monkeypatch.setattr(app.requests, "post", post)
    with app.app.test_client() as http:
        yield http, post


def test_message_lifecycle(client):
    http, post = client
    path = "/api/messages"
    created = http.post(path, json={"message": " 你好 "})
    assert created.status_code == 201
    record = {"id": 1, "message": "你好", "reply": "固定回复"}
    assert created.get_json() == record
    assert http.get(path).get_json() == [record]
    edited = http.patch(path + "/1", json={"message": "再见"})
    assert edited.status_code == 200
    record["message"] = "再见"
    assert edited.get_json() == record
    assert http.get(path).get_json() == [record]
    assert http.delete(path + "/1").status_code == 204
    assert http.get(path).get_json() == []
    post.assert_called_once()


def test_blank_message(client):
    http, post = client
    response = http.post("/api/messages", json={"message": "   "})
    assert response.status_code == 400
    assert "error" in response.get_json()
    assert http.get("/api/messages").get_json() == []
    post.assert_not_called()
