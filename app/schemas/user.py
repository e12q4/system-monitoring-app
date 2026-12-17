from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.user import UserRole


class UserBase(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: UserRole = UserRole.student
    group_name: Optional[str] = None


class UserCreate(UserBase):
    telegram_id: Optional[str] = None
    max_id: Optional[str] = None


class UserResponse(UserBase):
    id: int
    telegram_id: Optional[str] = None
    max_id: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True