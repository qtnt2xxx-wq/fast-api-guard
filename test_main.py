import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_sanitize():
    response = client.post("/api/sanitize", json={"text": "Hello <script>alert(1)</script> World"})
    assert response.status_code == 200
    data = response.json()
    assert "<script>" not in data["sanitized"]
    assert "Hello" in data["sanitized"]
    assert "World" in data["sanitized"]
