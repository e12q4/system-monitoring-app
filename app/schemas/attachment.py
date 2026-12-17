from pydantic import BaseModel
from typing import Optional  # <-- ДОБАВЛЕНО
from datetime import datetime
from app.models.attachment import AttachmentType


class AttachmentResponse(BaseModel):
    id: int
    ticket_id: int
    file_url: str
    file_type: AttachmentType
    file_size: Optional[int] = None
    created_at: datetime
    
    class Config:
        from_attributes = True