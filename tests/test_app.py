from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_valid_request():
    r = client.post("/classify", json={"text": "The system shall be fast."})
    assert r.status_code == 200
    assert 0 <= r.json()["vague_probability"] <= 1


def test_rejects_empty_text():
    assert client.post("/classify", json={"text": ""}).status_code == 422
