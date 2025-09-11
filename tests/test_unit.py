import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.mark.smoke
def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

@pytest.mark.regression
def test_create_alert_minimum_fields():
    payload = {"type": "flood", "severity": "high", "location": "Bowling Green, KY"}
    r = client.post("/alerts", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["type"] == "flood"
    assert data["severity"] == "high"
