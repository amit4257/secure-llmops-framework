from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "running"
def test_empty_prompt():
    response = client.post(
        "/generate",
        json={"prompt": ""}
    )
    assert response.status_code == 422
def test_missing_prompt():
    response = client.post(
        "/generate",
        json={}
    )
    assert response.status_code == 422