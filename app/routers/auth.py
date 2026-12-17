from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timedelta, timezone
import secrets

from app.database import get_db
from app.models.auth_token import AuthToken, AuthProvider, AuthTokenStatus
from app.models.user import User, UserRole
from app.schemas.auth import AuthTokenInit, AuthTokenResponse, AuthConfirmRequest, AuthConfirmResponse
from app.middleware.api_key import require_internal_api_key
from app.config import get_settings

router = APIRouter(prefix="/api/auth", tags=["auth"])
settings = get_settings()


@router.post("/init", response_model=AuthTokenResponse)
async def init_auth(data: AuthTokenInit, db: AsyncSession = Depends(get_db)):
    """Генерация временного токена для входа через бота (живёт 5 минут)"""
    # Генерируем безопасный случайный токен
    token = secrets.token_urlsafe(32)
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=5)
    
    new_token = AuthToken(
        token=token,
        provider=data.provider,
        expires_at=expires_at,
        status=AuthTokenStatus.pending
    )
    
    db.add(new_token)
    await db.commit()
    await db.refresh(new_token)
    
    return AuthTokenResponse(token=token, expires_at=new_token.expires_at)


@router.post("/confirm", response_model=AuthConfirmResponse)
async def confirm_auth(
    request: Request,
    data: AuthConfirmRequest,
    db: AsyncSession = Depends(get_db),
    _: bool = Depends(require_internal_api_key)  # Защита внутренним ключом!
):
    """Подтверждение токена от бота (Telegram/Max)"""
    # 1. Ищем токен
    result = await db.execute(
        select(AuthToken).where(
            AuthToken.token == data.token,
            AuthToken.status == AuthTokenStatus.pending,
            AuthToken.expires_at > datetime.now(timezone.utc)
        )
    )
    token_record = result.scalar_one_or_none()
    
    if not token_record:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"success": False, "error": {"code": "TOKEN_INVALID_OR_EXPIRED", "message": "Токен недействителен или истёк"}}
        )
    
    # 2. Ищем или создаём пользователя
    user = None
    is_new_user = False
    
    if data.provider == AuthProvider.telegram:
        result = await db.execute(select(User).where(User.telegram_id == data.messenger_user_id))
        user = result.scalar_one_or_none()
    elif data.provider == AuthProvider.max:
        result = await db.execute(select(User).where(User.max_id == data.messenger_user_id))
        user = result.scalar_one_or_none()
    
    if not user:
        is_new_user = True
        user = User(
            first_name=data.first_name,
            last_name=data.last_name,
            role=UserRole.student, # По умолчанию
            telegram_id=data.messenger_user_id if data.provider == AuthProvider.telegram else None,
            max_id=data.messenger_user_id if data.provider == AuthProvider.max else None
        )
        db.add(user)
        await db.flush() # Получаем user.id
    
    # 3. Обновляем токен
    token_record.status = AuthTokenStatus.confirmed
    token_record.user_id = user.id
    token_record.messenger_user_id = data.messenger_user_id
    token_record.confirmed_at = datetime.now(timezone.utc)
    
    await db.commit()
    
    return AuthConfirmResponse(
        success=True,
        data={
            "user_id": user.id,
            "is_new_user": is_new_user,
            "role": user.role.value
        }
    )