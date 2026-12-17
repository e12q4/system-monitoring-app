import os
import uuid
import shutil
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from typing import List, Optional
import json

from app.database import get_db
from app.models.ticket import Ticket, TicketStatus, TicketPriority, ticket_workstations
from app.models.workstation import Workstation, WorkstationStatus
from app.models.room import Room, RoomStatusColor
from app.models.attachment import Attachment, AttachmentType

router = APIRouter(prefix="/api/tickets", tags=["tickets"])

UPLOAD_DIR = "uploads/tickets"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_ticket(
    author_id: int = Form(...),
    room_id: int = Form(...),
    description: str = Form(...),
    priority: str = Form("normal"),
    workstation_ids: str = Form("[]"),
    ai_summary: Optional[str] = Form(None),
    files: Optional[UploadFile] = File(None),  # Один файл или None
    db: AsyncSession = Depends(get_db)
):
    """Создание заявки с опциональной загрузкой файлов"""
    
    try:
        # 1. Создаём заявку
        new_ticket = Ticket(
            author_id=author_id,
            room_id=room_id,
            description=description,
            priority=TicketPriority(priority),
            ai_summary=ai_summary,
            status=TicketStatus.new
        )
        db.add(new_ticket)
        await db.flush()
        
        # 2. Привязываем ПК
        try:
            ws_ids = json.loads(workstation_ids)
            for ws_id in ws_ids:
                stmt = ticket_workstations.insert().values(
                    ticket_id=new_ticket.id,
                    workstation_id=ws_id
                )
                await db.execute(stmt)
                
                # Обновляем статус ПК
                await db.execute(
                    update(Workstation)
                    .where(Workstation.id == ws_id)
                    .values(status=WorkstationStatus.broken if priority == "critical" else WorkstationStatus.warning)
                )
        except Exception as e:
            print(f"Warning: could not parse workstation_ids: {e}")
        
        # 3. Обновляем цвет аудитории
        new_room_color = RoomStatusColor.yellow if priority == "normal" else RoomStatusColor.red
        await db.execute(
            update(Room).where(Room.id == room_id).values(status_color=new_room_color)
        )
        
        # 4. Сохраняем файлы (если есть)
        if files:
            ticket_upload_dir = os.path.join(UPLOAD_DIR, str(new_ticket.id))
            os.makedirs(ticket_upload_dir, exist_ok=True)
            
            file = files  # Теперь это один файл, не список
            if file and file.filename:
                file_ext = file.filename.split(".")[-1].lower()
                if file_ext in ["jpg", "jpeg", "png", "webp"]:
                    f_type = AttachmentType.image
                elif file_ext in ["mp4", "mov"]:
                    f_type = AttachmentType.video
                else:
                    f_type = AttachmentType.image  # По умолчанию
                    
                unique_filename = f"{uuid.uuid4().hex}.{file_ext}"
                file_path = os.path.join(ticket_upload_dir, unique_filename)
                
                with open(file_path, "wb") as buffer:
                    shutil.copyfileobj(file.file, buffer)
                    
                relative_url = f"/uploads/tickets/{new_ticket.id}/{unique_filename}"
                attachment = Attachment(
                    ticket_id=new_ticket.id,
                    file_url=relative_url,
                    file_type=f_type,
                    file_size=file.size
                )
                db.add(attachment)
        
        await db.commit()
        await db.refresh(new_ticket)
        
        return {
            "success": True,
            "data": {
                "ticket_id": new_ticket.id,
                "status": new_ticket.status.value,
                "message": "Заявка успешно создана"
            }
        }
        
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при создании заявки: {str(e)}"
        )