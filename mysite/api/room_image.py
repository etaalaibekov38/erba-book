from fastapi import APIRouter, HTTPException, Depends, UploadFile, File
from typing import List
from sqlalchemy.orm import Session
from mysite.database.models import RoomImage, Room
from mysite.database.schema import RoomImageOutSchema
from mysite.database.db import SessionLocal
import shutil

room_image_router = APIRouter(prefix="/room-images")

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@room_image_router.post("/", response_model=RoomImageOutSchema)
async def upload_room_image(room_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=404, detail="Room not found")

    file_path = f"uploads/rooms/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    image_db = RoomImage(room_id=room_id, room_image=file_path)
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db


@room_image_router.get("/", response_model=List[RoomImageOutSchema])
async def list_room_images(db: Session = Depends(get_db)):
    return db.query(RoomImage).all()


@room_image_router.delete("/{image_id}")
async def delete_room_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(RoomImage).filter(RoomImage.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=404, detail="Room Image not found")

    db.delete(image_db)
    db.commit()
    return {"message": "Room Image deleted successfully"}