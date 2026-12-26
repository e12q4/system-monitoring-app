from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timedelta, timezone
import secrets

from app.database import get_db
from app.models.auth_token import AuthToken, AuthProvider, AuthTokenStatus
from app.models.user import User, UserRole
from app.schemas.auth import AuthTokenInit, AuthTokenResponse
from app.config import get_settings

router = APIRouter(prefix="/api/auth", tags=["auth"])
settings = get_settings()


@router.post("/init", response_model=AuthTokenResponse)
async def init_auth(data: AuthTokenInit, db: AsyncSession = Depends(get_db)):
    """Генерация временного токена и 6-значного кода для входа через бота (живёт 5 минут)"""
    # Генерируем безопасный случайный токен
    token = secrets.token_urlsafe(32)
    
    # Генерируем 6-значный код для отображения пользователю
    code = str(secrets.randbelow(900000) + 100000)
    
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=5)
    
    new_token = AuthToken(
        token=token,
        code=code,  # ← ДОБАВЛЕНО
        provider=data.provider,
        purpose="login",  # ← ДОБАВЛЕНО (для совместимости с Next.js)
        expires_at=expires_at,
        status=AuthTokenStatus.pending
    )
    
    db.add(new_token)
    await db.commit()
    await db.refresh(new_token)
    
    return AuthTokenResponse(
        token=token,
        code=code,  # ← ДОБАВЛЕНО
        expires_at=new_token.expires_at
    )