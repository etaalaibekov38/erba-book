from fastapi import FastAPI
import uvicorn
from mysite.api.auth import auth_router
from mysite.admin.setup import setup_admin



from fastapi import FastAPI
from mysite.api.users import user_router
from mysite.api.service import service_router
from mysite.api.room_image import room_image_router
from mysite.api.room import room_router
from mysite.api.review import review_router
from mysite.api.hotel_image import hotel_image_router
from mysite.api.hotel import hotel_router
from mysite.api.country import country_router
from mysite.api.city import city_router
from mysite.api.booking import booking_router


shop_app = FastAPI(title="KOYAS-BOOKING")

shop_app.include_router(user_router, prefix="/users", tags=["Users"])
shop_app.include_router(country_router, prefix="/countries", tags=["Countries"])
shop_app.include_router(city_router, prefix="/cities", tags=["Cities"])
shop_app.include_router(service_router, prefix="/services", tags=["Services"])
shop_app.include_router(hotel_router, prefix="/hotels", tags=["Hotels"])
shop_app.include_router(hotel_image_router, prefix="/hotel-images", tags=["Hotel Images"])
shop_app.include_router(room_router, prefix="/rooms", tags=["Rooms"])
shop_app.include_router(room_image_router, prefix="/room-images", tags=["Room Images"])
shop_app.include_router(review_router, prefix="/reviews", tags=["Reviews"])
shop_app.include_router(booking_router, prefix="/bookings", tags=["Bookings"])
setup_admin(shop_app)

shop_app.include_router(auth_router)
if __name__ == '__main__':
    uvicorn.run(shop_app, host="127.0.0.1", port=8000)