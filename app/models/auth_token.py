from sqlalchemy import Column, Integer, String, DateTime, Enum, ForeignKey
from sqlalchemy.sql import func
from app.database import Base
import enum


class AuthProvider(str, enum.Enum):
    telegram = "telegram"
    max = "max"


class AuthTokenStatus(str, enum.Enum):
    pending = "pending"
    confirmed = "confirmed"
    expired = "expired"


class AuthToken(Base):
    __tablename__ = "auth_tokens"
    
    id = Column(Integer, primary_key=True, index=True)
    token = Column(String(64), unique=True, nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    provider = Column(Enum(AuthProvider), nullable=False)
    status = Column(
        Enum(AuthTokenStatus),
        nullable=False,
        default=AuthTokenStatus.pending,
        index=True
    )
    provider = Column(Enum(AuthProvider, name="auth_provider"), nullable=False)
    status = Column(Enum(AuthTokenStatus, name="auth_token_status"), nullable=False, default=AuthTokenStatus.pending, index=True)
    messenger_user_id = Column(String(50), nullable=True)
    expires_at = Column(DateTime(timezone=True), nullable=False, index=True)
    confirmed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())