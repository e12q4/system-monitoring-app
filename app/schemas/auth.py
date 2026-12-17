from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.auth_token import AuthProvider, AuthTokenStatus


class AuthTokenInit(BaseModel):
    """Запрос на создание токена авторизации"""
    provider: AuthProvider


class AuthTokenResponse(BaseModel):
    """Ответ с созданным токеном"""
    token: str
    expires_at: datetime


class AuthConfirmRequest(BaseModel):
    """Запрос подтверждения токена от бота"""
    token: str = Field(..., description="Токен из диплинка или 6-значный код")
    provider: AuthProvider
    messenger_user_id: str = Field(..., description="ID пользователя в мессенджере")
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None


class AuthConfirmResponse(BaseModel):
    """Ответ после подтверждения"""
    success: bool
    data: dict


class NotifyRequest(BaseModel):
    """Запрос уведомления о новой заявке (от Next.js к ботам)"""
    ticket_id: int
    room: dict
    workstations: list
    author: dict
    description: str
    attachments: list = []
    admin_panel_url: str
    created_at: str