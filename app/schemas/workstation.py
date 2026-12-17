from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime
from app.models.workstation import WorkstationStatus


class WorkstationBase(BaseModel):
    label: str = Field(..., max_length=50, description="Название, например 'PC-01'")
    pos_x: float
    pos_y: float


class WorkstationCreate(WorkstationBase):
    room_id: int
    status: WorkstationStatus = WorkstationStatus.ok
    specs: dict = Field(default_factory=dict, description="Характеристики ПК для ИИ")
    qr_token: Optional[str] = None


class WorkstationResponse(WorkstationBase):
    id: int
    room_id: int
    status: WorkstationStatus
    specs: dict
    qr_token: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class WorkstationWithRoom(WorkstationResponse):
    """ПК с информацией об аудитории"""
    room_number: Optional[str] = None
    room_floor: Optional[int] = None