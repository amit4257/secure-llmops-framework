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

def test_metrics_endpoint():
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "llm_inference_requests_total" in response.text
    assert "llm_inference_latency_seconds" in response.text
    assert "llm_tokens_per_second" in response.text