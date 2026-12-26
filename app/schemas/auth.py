from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class AuthTokenInit(BaseModel):
    provider: str  # "telegram" или "max"


class AuthTokenResponse(BaseModel):
    token: str
    code: str  # ← ДОБАВЛЕНО
    expires_at: datetime
    
    class Config:
        from_attributes = True