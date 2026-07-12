from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["service"] == "nexus6"


def test_mesh_send():
    r = client.post("/api/mesh/send", json={"to_node": "n1", "payload": "hello"})
    assert r.status_code == 200
    body = r.json()
    assert body["from_node"] == "local"
    assert body["payload"] == "hello"
