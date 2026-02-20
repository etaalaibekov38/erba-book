from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
from sqlalchemy.orm import Session
from mysite.database.models import Room, Hotel
from mysite.database.schema import RoomInputSchema, RoomOutSchema
from mysite.database.db import SessionLocal

room_router = APIRouter(prefix="/rooms")

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@room_router.post("/", response_model=RoomOutSchema)
async def create_room(room: RoomInputSchema, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == room.hotel_id).first()
    if not hotel_db:
        raise HTTPException(status_code=404, detail="Hotel not found")

    room_db = Room(
        hotel_id=room.hotel_id,
        room_number=room.room_number,
        price=room.price,
        room_type=room.room_type,
        room_status=room.room_status,
        description=room.description
    )
    db.add(room_db)
    db.commit()
    db.refresh(room_db)
    return room_db


@room_router.get("/", response_model=List[RoomOutSchema])
async def list_rooms(db: Session = Depends(get_db)):
    return db.query(Room).all()


@room_router.get("/{room_id}", response_model=RoomOutSchema)
async def get_room(room_id: int, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=404, detail="Room not found")
    return room_db


@room_router.put("/{room_id}", response_model=RoomOutSchema)
async def update_room(room_id: int, room: RoomInputSchema, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=404, detail="Room not found")

    for key, value in room.dict().items():
        setattr(room_db, key, value)

    db.commit()
    db.refresh(room_db)
    return room_db


@room_router.delete("/{room_id}")
async def delete_room(room_id: int, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=404, detail="Room not found")

    db.delete(room_db)
    db.commit()
    return {"message": "Room deleted successfully"}