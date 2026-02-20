from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from .models import StatusChoices

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int] = None
    phone_number: Optional[str] = None
    avatar: Optional[str] = None
    user_role: Optional[str] = "client"

class UserLoginSchema(BaseModel):
    username: str
    password: str

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    avatar: Optional[str]
    status: Optional[StatusChoices]
    user_role: str
    country_id: Optional[int]
    registration_date: datetime

    model_config = {"from_attributes": True}

class CountryInputSchema(BaseModel):
    country_name: str
    country_image: Optional[str] = None

class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: Optional[str]

    model_config = {"from_attributes": True}

class CityInputSchema(BaseModel):
    city_name: str
    city_image: Optional[str] = None
    country_id: Optional[int] = None

class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: Optional[str]
    country_id: Optional[int]

    model_config = {"from_attributes": True}

class ServiceInputSchema(BaseModel):
    service_name: str
    service_image: Optional[str] = None

class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: Optional[str]

    model_config = {"from_attributes": True}

class HotelInputSchema(BaseModel):
    hotel_name: str
    country_id: int
    street: str
    postal_code: int
    hotel_stars: int
    description: str
    service_ids: Optional[List[int]] = []

class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    country_id: int
    street: str
    postal_code: int
    hotel_stars: int
    description: str
    services: List[ServiceOutSchema] = []

    model_config = {"from_attributes": True}

class HotelImageInputSchema(BaseModel):
    hotel_id: int
    hotel_image: str

class HotelImageOutSchema(BaseModel):
    id: int
    hotel_id: int
    hotel_image: str

    model_config = {"from_attributes": True}

class RoomInputSchema(BaseModel):
    hotel_id: int
    room_number: int
    price: int
    room_type: str
    room_status: Optional[str] = "Free"
    description: str

class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    price: int
    room_type: str
    room_status: str
    description: str

    model_config = {"from_attributes": True}

class RoomImageInputSchema(BaseModel):
    room_id: int
    room_image: str
class RoomImageOutSchema(BaseModel):
    id: int
    room_id: int
    room_image: str

    model_config = {"from_attributes": True}
class ReviewInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    rating: int
    comment: str

class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    rating: int
    comment: str
    created_date: datetime

    model_config = {"from_attributes": True}

class BookingInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    room_id: int
    check_in: datetime
    check_out: datetime

class BookingOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    room_id: int
    check_in: datetime
    check_out: datetime
    created_date: datetime

    model_config = {"from_attributes": True}