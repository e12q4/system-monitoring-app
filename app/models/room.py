from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base
import enum


class RoomStatusColor(str, enum.Enum):
    green = "green"
    yellow = "yellow"
    red = "red"


class Room(Base):
    __tablename__ = "rooms"
    
    id = Column(Integer, primary_key=True, index=True)
    number = Column(String(20), unique=True, nullable=False, index=True)
    floor = Column(Integer, nullable=False)
    svg_coords = Column(JSONB, nullable=False)  # {"points": [[0,0], [200,0], ...]}
    status_color = Column(
        Enum(RoomStatusColor),
        nullable=False,
        default=RoomStatusColor.green
    )
    status_color = Column(Enum(RoomStatusColor, name="room_status_color"), nullable=False, default=RoomStatusColor.green)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Связи
    workstations = relationship("Workstation", back_populates="room", lazy="selectin")
    tickets = relationship("Ticket", back_populates="room", lazy="selectin")