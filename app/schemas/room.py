from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime
from app.models.room import RoomStatusColor


class RoomBase(BaseModel):
    number: str = Field(..., max_length=20, description="Номер аудитории, например '301'")
    floor: int = Field(..., description="Этаж")
    svg_coords: dict = Field(..., description="Координаты полигона для SVG")


class RoomCreate(RoomBase):
    status_color: RoomStatusColor = RoomStatusColor.green


class RoomResponse(RoomBase):
    id: int
    status_color: RoomStatusColor
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class RoomWithWorkstations(RoomResponse):
    """Аудитория с полным списком ПК"""
    workstations: List[Any] = []
    open_tickets_count: int = 0