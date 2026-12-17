from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime
from app.models.ticket import TicketStatus, TicketPriority


class TicketBase(BaseModel):
    description: str = Field(..., min_length=10, description="Описание проблемы")


class TicketCreate(TicketBase):
    room_id: int
    workstation_ids: List[int] = Field(default_factory=list, description="Список ID затронутых ПК")
    priority: TicketPriority = TicketPriority.normal
    ai_summary: Optional[str] = None
    ai_advice_shown: bool = False


class TicketResponse(TicketBase):
    id: int
    author_id: int
    room_id: int
    status: TicketStatus
    priority: TicketPriority
    ai_summary: Optional[str] = None
    ai_advice_shown: bool
    resolved_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TicketUpdate(BaseModel):
    status: TicketStatus


class TicketDetailed(TicketResponse):
    """Заявка с полной информацией"""
    author: Any = None
    room: Any = None
    workstations: List[Any] = []
    attachments: List[Any] = []


class TicketListResponse(BaseModel):
    """Ответ для списка заявок"""
    id: int
    description: str
    status: TicketStatus
    priority: TicketPriority
    created_at: datetime
    room_number: Optional[str] = None
    author_name: Optional[str] = None
    workstation_labels: List[str] = []
    
    class Config:
        from_attributes = True