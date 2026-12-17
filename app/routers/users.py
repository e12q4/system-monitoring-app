from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse, UserCreate


router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/", response_model=List[UserResponse])
async def get_users(db: AsyncSession = Depends(get_db)):
    """Получить список всех пользователей"""
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    """Получить пользователя по ID"""
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user


@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    """Создать нового пользователя"""
    # Проверка уникальности telegram_id и max_id
    if user_data.telegram_id:
        result = await db.execute(
            select(User).where(User.telegram_id == user_data.telegram_id)
        )
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=400,
                detail="User with this telegram_id already exists"
            )
    
    if user_data.max_id:
        result = await db.execute(
            select(User).where(User.max_id == user_data.max_id)
        )
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=400,
                detail="User with this max_id already exists"
            )
    
    user = User(**user_data.model_dump())
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    return user