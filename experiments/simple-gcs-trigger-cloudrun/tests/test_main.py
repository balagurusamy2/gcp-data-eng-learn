import json
from pathlib import Path

import pytest
from functions_framework import create_app

SOURCE = str(Path(__file__).resolve().parents[1] / "src" / "main.py")


@pytest.fixture
def client():
    return create_app("on_object", SOURCE, "cloudevent").test_client()


def deliver(client, data):
    headers = {
        "ce-id": "1",
        "ce-specversion": "1.0",
        "ce-source": "//storage.googleapis.com/projects/_/buckets/uploads",
        "ce-type": "google.cloud.storage.object.v1.finalized",
    }
    return client.post("/", json=data, headers=headers)


def logged(capsys):
    lines = capsys.readouterr().out.splitlines()
    return [json.loads(line) for line in lines if line.startswith("{")]


@pytest.mark.parametrize("name", ["report.csv", "my folder/with spaces/"])
def test_ac_3_1_logs_bucket_and_object(client, capsys, name):
    response = deliver(client, {"bucket": "uploads", "name": name})
    assert response.status_code == 200
    assert logged(capsys) == [
        {"severity": "INFO", "message": "object received", "bucket": "uploads", "object": name}
    ]


@pytest.mark.parametrize("data", [{}, {"bucket": "uploads"}, {"name": "report.csv"}, "not an object"])
def test_ac_3_2_incomplete_event_is_logged_and_acknowledged(client, capsys, data):
    response = deliver(client, data)
    assert response.status_code == 200
    assert [entry["severity"] for entry in logged(capsys)] == ["ERROR"]
