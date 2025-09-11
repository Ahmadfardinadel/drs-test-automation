import pytest, uuid
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.mark.smoke
def test_alert_assignment_flow_smoke():
    a = client.post("/alerts", json={"type": "earthquake", "severity": "medium", "location": "KY"}).json()
    unique_name = f"Team-{uuid.uuid4().hex[:6]}"
    r = client.post("/responders", json={"name": unique_name, "skill": "rescue"}).json()
    asg = client.post("/assign", json={"alert_id": a["id"], "responder_id": r["id"]})
    assert asg.status_code == 201

@pytest.mark.regression
def test_duplicate_assignment_rejected():
    a = client.post("/alerts", json={"type": "flood", "severity": "high", "location": "KY"}).json()
    unique_name = f"Team-{uuid.uuid4().hex[:6]}"
    r = client.post("/responders", json={"name": unique_name, "skill": "medical"}).json()
    ok = client.post("/assign", json={"alert_id": a["id"], "responder_id": r["id"]})
    assert ok.status_code == 201
    dup = client.post("/assign", json={"alert_id": a["id"], "responder_id": r["id"]})
    assert dup.status_code == 409
