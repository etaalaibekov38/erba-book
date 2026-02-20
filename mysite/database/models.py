# mysite/database/models.py
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text, DateTime, ForeignKey, Table, Column, Enum
from typing import Optional, List
from datetime import datetime
from enum import Enum as PyEnum
from .db import Base
class StatusChoices(str, PyEnum):
    gold = "Gold"
    silver = "Silver"
    bronze = "Bronze"
    simple = "Simple"
class RoomType(str, PyEnum):
    LUX = "ЛЮКС"
    SEMI_LUX = "ПОЛУЛЮКС"
    FAMILY = "СЕМЕЙНЫЙ"
    ECONOM = "ЭКОНОМ"
    SINGLE = "ОДНОМЕСТНЫЙ"

class RoomStatus(str, PyEnum):
    Employment = "Employment"
    Booked = "Booked"
    Free = "Free"

class Country(Base):
    __tablename__ = "country"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_name: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    country_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    users: Mapped[List['UserProfile']] = relationship(back_populates="country", cascade="all, delete-orphan")
    cities: Mapped[List['City']] = relationship(back_populates="country", cascade="all, delete-orphan")



class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    token: Mapped[Optional[str]] = mapped_column(String, unique=True, nullable=False)
    user_id: Mapped[Optional[str]] = mapped_column(String, unique=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

class UserProfile(Base):
    __tablename__ = "user_profile"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(50))
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    avatar: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    user_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    user_role: Mapped[str] = mapped_column(String(20), default="client")
    registration_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey("country.id"), nullable=True)

    country: Mapped[Optional[Country]] = relationship(back_populates="users")
    bookings: Mapped[List['Booking']] = relationship(back_populates="user", cascade="all, delete-orphan")
    reviews: Mapped[List['Review']] = relationship(back_populates="user", cascade="all, delete-orphan")

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

class City(Base):
    __tablename__ = "city"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    city_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey("country.id"), nullable=True)

    country: Mapped[Optional[Country]] = relationship(back_populates="cities")
    hotels: Mapped[List['Hotel']] = relationship(back_populates="city", cascade="all, delete-orphan")


class Service(Base):
    __tablename__ = "service"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(String(60), unique=True, nullable=False)
    service_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)


hotel_service_association = Table(
    "hotel_service_association",
    Base.metadata,
    Column("hotel_id", ForeignKey("hotel.id"), primary_key=True),
    Column("service_id", ForeignKey("service.id"), primary_key=True)
)

class Hotel(Base):
    __tablename__ = "hotel"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(50), nullable=False)
    city_id: Mapped[int] = mapped_column(ForeignKey("city.id"))
    street: Mapped[str] = mapped_column(String(90))
    postal_code: Mapped[int] = mapped_column(Integer)
    hotel_stars: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text)
    city: Mapped[City] = relationship(back_populates="hotels")
    services: Mapped[List[Service]] = relationship(secondary=hotel_service_association)
    rooms: Mapped[List['Room']] = relationship(back_populates="hotel", cascade="all, delete-orphan")
    reviews: Mapped[List['Review']] = relationship(back_populates="hotel", cascade="all, delete-orphan")
    bookings: Mapped[List['Booking']] = relationship(back_populates="hotel", cascade="all, delete-orphan")
    images: Mapped[List['HotelImage']] = relationship(back_populates="hotel", cascade="all, delete-orphan")


class HotelImage(Base):
    __tablename__ = "hotel_image"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    hotel_image: Mapped[str] = mapped_column(String, nullable=True)

    hotel: Mapped[Hotel] = relationship(back_populates="images")


class Room(Base):
    __tablename__ = "room"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    room_number: Mapped[int] = mapped_column(Integer)
    price: Mapped[int] = mapped_column(Integer)
    room_type: Mapped[RoomType] = mapped_column(Enum(RoomType, native_enum=False))
    room_status: Mapped[RoomStatus] = mapped_column(Enum(RoomStatus, native_enum=False), default=RoomStatus.Free)
    description: Mapped[str] = mapped_column(Text)

    hotel: Mapped[Hotel] = relationship(back_populates="rooms")
    bookings: Mapped[List['Booking']] = relationship(back_populates="room", cascade="all, delete-orphan")
    images: Mapped[List['RoomImage']] = relationship(back_populates="room", cascade="all, delete-orphan")


class RoomImage(Base):
    __tablename__ = "room_image"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_id: Mapped[int] = mapped_column(ForeignKey("room.id"))
    room_image: Mapped[str] = mapped_column(String)

    room: Mapped[Room] = relationship(back_populates="images")


class Review(Base):
    __tablename__ = "review"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user_profile.id"))
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped[UserProfile] = relationship(back_populates="reviews")
    hotel: Mapped[Hotel] = relationship(back_populates="reviews")


class Booking(Base):
    __tablename__ = "booking"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user_profile.id"))
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    room_id: Mapped[int] = mapped_column(ForeignKey("room.id"))
    check_in: Mapped[datetime] = mapped_column(DateTime)
    check_out: Mapped[datetime] = mapped_column(DateTime)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped[UserProfile] = relationship(back_populates="bookings")
    hotel: Mapped[Hotel] = relationship(back_populates="bookings")
    room: Mapped[Room] = relationship(back_populates="bookings")