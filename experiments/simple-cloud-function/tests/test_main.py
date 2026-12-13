from pathlib import Path

import pytest
from functions_framework import create_app

SOURCE = str(Path(__file__).resolve().parents[1] / "src" / "main.py")


@pytest.fixture
def client():
    return create_app("hello", SOURCE, "http").test_client()


def test_ac_2_2_greets_by_name(client):
    response = client.get("/?name=x")
    assert response.status_code == 200
    assert response.get_json() == {"message": "hello x"}


@pytest.mark.parametrize("url", ["/", "/?name="])
def test_ac_2_2_greets_the_world_without_a_name(client, url):
    assert client.get(url).get_json() == {"message": "hello world"}
