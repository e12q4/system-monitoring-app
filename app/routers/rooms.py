from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List

from app.database import get_db
from app.models.room import Room
from app.models.workstation import Workstation
from app.schemas.room import RoomResponse, RoomWithWorkstations
from app.schemas.workstation import WorkstationWithRoom

router = APIRouter(prefix="/api", tags=["rooms & workstations"])


@router.get("/rooms", response_model=List[RoomResponse])
async def get_rooms(db: AsyncSession = Depends(get_db)):
    """Получить список всех аудиторий с цветовым статусом"""
    result = await db.execute(select(Room).order_by(Room.floor, Room.number))
    return result.scalars().all()


@router.get("/rooms/{room_id}", response_model=RoomWithWorkstations)
async def get_room_details(room_id: int, db: AsyncSession = Depends(get_db)):
    """Получить детали аудитории и все ПК в ней"""
    result = await db.execute(select(Room).where(Room.id == room_id))
    room = result.scalar_one_or_none()
    
    if not room:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Аудитория не найдена")
    
    # Подсчёт открытых заявок для этой аудитории (упрощённо)
    # В реальном проекте здесь будет JOIN с tickets
    open_tickets_count = 0 
    
    return RoomWithWorkstations(
        id=room.id,
        number=room.number,
        floor=room.floor,
        svg_coords=room.svg_coords,
        status_color=room.status_color,
        created_at=room.created_at,
        updated_at=room.updated_at,
        workstations=room.workstations,
        open_tickets_count=open_tickets_count
    )


@router.get("/workstations/by-qr/{qr_token}", response_model=WorkstationWithRoom)
async def get_workstation_by_qr(qr_token: str, db: AsyncSession = Depends(get_db)):
    """Быстрый поиск аудитории и ПК при сканировании QR-кода в PWA"""
    result = await db.execute(
        select(Workstation, Room.number, Room.floor)
        .join(Room, Workstation.room_id == Room.id)
        .where(Workstation.qr_token == qr_token)
    )
    row = result.first()
    
    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ПК с таким QR-кодом не найден")
    
    workstation, room_number, room_floor = row
    
    return WorkstationWithRoom(
        id=workstation.id,
        room_id=workstation.room_id,
        label=workstation.label,
        pos_x=workstation.pos_x,
        pos_y=workstation.pos_y,
        status=workstation.status,
        specs=workstation.specs,
        qr_token=workstation.qr_token,
        created_at=workstation.created_at,
        updated_at=workstation.updated_at,
        room_number=room_number,
        room_floor=room_floor
    )