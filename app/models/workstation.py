from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base
import enum


class WorkstationStatus(str, enum.Enum):
    ok = "ok"
    warning = "warning"
    broken = "broken"


class Workstation(Base):
    __tablename__ = "workstations"
    
    id = Column(Integer, primary_key=True, index=True)
    room_id = Column(Integer, ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False, index=True)
    label = Column(String(50), nullable=False)  # например, "PC-01"
    pos_x = Column(Float, nullable=False)
    pos_y = Column(Float, nullable=False)
    status = Column(
        Enum(WorkstationStatus),
        nullable=False,
        default=WorkstationStatus.ok
    )
    status = Column(Enum(WorkstationStatus, name="workstation_status"), nullable=False, default=WorkstationStatus.ok)
    specs = Column(JSONB, nullable=False, default=dict)  # характеристики для ИИ
    qr_token = Column(String(64), unique=True, nullable=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Связи
    room = relationship("Room", back_populates="workstations")
    tickets = relationship("Ticket", secondary="ticket_workstations", back_populates="workstations", lazy="selectin")