from fastapi.testclient import TestClient
from app2 import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
