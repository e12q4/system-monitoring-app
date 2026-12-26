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


class AuthToken(Base):
    __tablename__ = "auth_tokens"
    
    id = Column(Integer, primary_key=True, index=True)
    token = Column(String(255), nullable=False, unique=True, index=True)
    code = Column(String(6), nullable=True, index=True)  # ← ДОБАВЛЕНО
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    provider = Column(Enum(AuthProvider, name="auth_provider"), nullable=False)
    purpose = Column(String(10), nullable=False, default="login")  # ← ДОБАВЛЕНО
    link_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)  # ← ДОБАВЛЕНО
    status = Column(Enum(AuthTokenStatus, name="auth_token_status"), nullable=False, default=AuthTokenStatus.pending, index=True)
    expires_at = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    confirmed_at = Column(DateTime(timezone=True), nullable=True)