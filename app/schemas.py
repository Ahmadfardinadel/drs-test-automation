from pydantic import BaseModel, Field

class AlertCreate(BaseModel):
    type: str = Field(..., examples=["earthquake", "flood"])
    severity: str = Field(..., examples=["low", "medium", "high"])
    location: str

class AlertOut(AlertCreate):
    id: int
    class Config:
        from_attributes = True

class ResponderCreate(BaseModel):
    name: str
    skill: str = Field(..., examples=["medical", "rescue", "logistics"])

class ResponderOut(ResponderCreate):
    id: int
    class Config:
        from_attributes = True

class AssignmentCreate(BaseModel):
    alert_id: int
    responder_id: int

class AssignmentOut(BaseModel):
    id: int
    alert_id: int
    responder_id: int
    class Config:
        from_attributes = True
