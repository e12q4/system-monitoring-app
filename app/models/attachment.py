from sqlalchemy import Column, Integer, String, DateTime, Enum, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base
import enum


class AttachmentType(str, enum.Enum):
    image = "image"
    video = "video"


class Attachment(Base):
    __tablename__ = "attachments"
    
    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(Integer, ForeignKey("tickets.id", ondelete="CASCADE"), nullable=False, index=True)
    file_url = Column(String(500), nullable=False)  # путь: /uploads/tickets/105/photo1.jpg
    file_type = Column(Enum(AttachmentType), nullable=False)
    file_type = Column(Enum(AttachmentType, name="attachment_type"), nullable=False)
    file_size = Column(Integer, nullable=True)  # размер в байтах
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Связи
    ticket = relationship("Ticket", back_populates="attachments")