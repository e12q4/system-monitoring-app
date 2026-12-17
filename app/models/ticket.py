from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Enum, ForeignKey, Table
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base
import enum


class TicketStatus(str, enum.Enum):
    new = "new"
    in_progress = "in_progress"
    resolved = "resolved"


class TicketPriority(str, enum.Enum):
    normal = "normal"
    critical = "critical"


# Таблица связи "многие-ко-многим"
ticket_workstations = Table(
    "ticket_workstations",
    Base.metadata,
    Column("ticket_id", Integer, ForeignKey("tickets.id", ondelete="CASCADE"), primary_key=True),
    Column("workstation_id", Integer, ForeignKey("workstations.id", ondelete="CASCADE"), primary_key=True),
)


class Ticket(Base):
    __tablename__ = "tickets"
    
    id = Column(Integer, primary_key=True, index=True)
    author_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    room_id = Column(Integer, ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False, index=True)
    description = Column(Text, nullable=False)
    
    # ИСПРАВЛЕНО: явно указано имя типа в БД
    status = Column(
        Enum(TicketStatus, name="ticket_status"),
        nullable=False,
        default=TicketStatus.new,
        index=True
    )
    priority = Column(
        Enum(TicketPriority, name="ticket_priority"),
        nullable=False,
        default=TicketPriority.normal
    )
    
    ai_summary = Column(Text, nullable=True)
    ai_advice_shown = Column(Boolean, nullable=False, default=False)
    resolved_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Связи
    author = relationship("User", lazy="selectin")
    room = relationship("Room", back_populates="tickets", lazy="selectin")
    workstations = relationship("Workstation", secondary=ticket_workstations, back_populates="tickets", lazy="selectin")
    attachments = relationship("Attachment", back_populates="ticket", lazy="selectin", cascade="all, delete-orphan")