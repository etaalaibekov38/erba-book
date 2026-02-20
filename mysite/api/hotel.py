from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
from sqlalchemy.orm import Session
from mysite.database.models import Hotel, Service, HotelImage
from mysite.database.schema import HotelInputSchema, HotelOutSchema
from mysite.database.schema import ServiceOutSchema
from mysite.database.db import SessionLocal

hotel_router = APIRouter(prefix="/hotels")


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@hotel_router.post("/", response_model=HotelOutSchema)
async def create_hotel(hotel: HotelInputSchema, db: Session = Depends(get_db)):
    hotel_db = Hotel(
        hotel_name=hotel.hotel_name,
        city_id=hotel.country_id,  # city_id
        street=hotel.street,
        postal_code=hotel.postal_code,
        hotel_stars=hotel.hotel_stars,
        description=hotel.description
    )

    if hotel.service_ids:
        services = db.query(Service).filter(Service.id.in_(hotel.service_ids)).all()
        hotel_db.services = services

    db.add(hotel_db)
    db.commit()
    db.refresh(hotel_db)
    return hotel_db


@hotel_router.get("/", response_model=List[HotelOutSchema])
async def list_hotels(db: Session = Depends(get_db)):
    return db.query(Hotel).all()


@hotel_router.get("/{hotel_id}", response_model=HotelOutSchema)
async def get_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(status_code=404, detail="Hotel not found")
    return hotel_db


@hotel_router.put("/{hotel_id}", response_model=HotelOutSchema)
async def update_hotel(hotel_id: int, hotel: HotelInputSchema, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(status_code=404, detail="Hotel not found")

    for key, value in hotel.dict(exclude={"service_ids"}).items():
        setattr(hotel_db, key, value)

    if hotel.service_ids is not None:
        services = db.query(Service).filter(Service.id.in_(hotel.service_ids)).all()
        hotel_db.services = services

    db.commit()
    db.refresh(hotel_db)
    return hotel_db


@hotel_router.delete("/{hotel_id}")
async def delete_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(status_code=404, detail="Hotel not found")

    db.delete(hotel_db)
    db.commit()
    return {"message": "Hotel deleted successfully"}