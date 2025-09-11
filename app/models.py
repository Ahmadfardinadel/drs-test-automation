from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, UniqueConstraint

class Base(DeclarativeBase):
    pass

class Alert(Base):
    __tablename__ = "alerts"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    type: Mapped[str] = mapped_column(String(32))
    severity: Mapped[str] = mapped_column(String(16))
    location: Mapped[str] = mapped_column(String(128))
    assignments: Mapped[list["Assignment"]] = relationship(
        "Assignment", back_populates="alert", cascade="all, delete-orphan"
    )

class Responder(Base):
    __tablename__ = "responders"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(64), unique=True)
    skill: Mapped[str] = mapped_column(String(32))
    assignments: Mapped[list["Assignment"]] = relationship(
        "Assignment", back_populates="responder", cascade="all, delete-orphan"
    )

class Assignment(Base):
    __tablename__ = "assignments"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    alert_id: Mapped[int] = mapped_column(ForeignKey("alerts.id"))
    responder_id: Mapped[int] = mapped_column(ForeignKey("responders.id"))

    alert: Mapped["Alert"] = relationship("Alert", back_populates="assignments")
    responder: Mapped["Responder"] = relationship("Responder", back_populates="assignments")

    __table_args__ = (
        UniqueConstraint("alert_id", "responder_id", name="uq_alert_responder"),
    )
