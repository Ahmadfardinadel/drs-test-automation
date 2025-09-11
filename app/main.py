from fastapi import FastAPI, Depends, HTTPException, Request, Response
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import logging, uuid

from .db import get_session, engine
from .models import Base, Alert, Responder, Assignment
from . import schemas as s

# DB init
Base.metadata.create_all(bind=engine)

# basic structured logging
logger = logging.getLogger("drs")
logging.basicConfig(level=logging.INFO, format="%(message)s")

app = FastAPI(title="Disaster Response Coordination API", version="0.2.0")

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    req_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    response: Response = await call_next(request)
    response.headers["X-Request-ID"] = req_id
    logger.info({"event": "request", "path": request.url.path, "method": request.method, "req_id": req_id})
    return response

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/alerts", response_model=s.AlertOut, status_code=201)
def create_alert(alert: s.AlertCreate, db: Session = Depends(get_session)):
    row = Alert(type=alert.type, severity=alert.severity, location=alert.location)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

@app.get("/alerts", response_model=list[s.AlertOut])
def list_alerts(db: Session = Depends(get_session)):
    return db.query(Alert).all()

@app.post("/responders", response_model=s.ResponderOut, status_code=201)
def create_responder(res: s.ResponderCreate, db: Session = Depends(get_session)):
    row = Responder(name=res.name, skill=res.skill)
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Responder name must be unique")
    db.refresh(row)
    return row

@app.get("/responders", response_model=list[s.ResponderOut])
def list_responders(db: Session = Depends(get_session)):
    return db.query(Responder).all()

@app.post("/assign", response_model=s.AssignmentOut, status_code=201)
def assign(payload: s.AssignmentCreate, db: Session = Depends(get_session)):
    alert = db.get(Alert, payload.alert_id)
    responder = db.get(Responder, payload.responder_id)
    if not alert or not responder:
        raise HTTPException(status_code=404, detail="Alert or Responder not found")

    existing = (
        db.query(Assignment)
        .filter(Assignment.alert_id == alert.id, Assignment.responder_id == responder.id)
        .first()
    )
    if existing:
        raise HTTPException(status_code=409, detail="Responder already assigned to this alert")

    row = Assignment(alert_id= alert.id, responder_id= responder.id)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

@app.get("/alerts/{alert_id}/assignments", response_model=list[s.AssignmentOut])
def list_assignments(alert_id: int, db: Session = Depends(get_session)):
    return db.query(Assignment).filter(Assignment.alert_id == alert_id).all()
