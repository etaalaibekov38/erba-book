from mysite.database.models import UserProfile, City,Country, Service, Hotel, HotelImage,Room,RoomImage, Booking
from sqladmin import ModelView
from mysite.database.models import RefreshToken

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.token, RefreshToken.user_id]

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]
class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.hotel_name]
class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.hotel_image]
class RoomAdmin(ModelView, model=Room):
    column_list = [Room.room_number]
class RoomImageAdmin(ModelView, model=RoomImage):
    column_list = [RoomImage.room_image]
class CityAdmin(ModelView, model=City):
    column_list = [City.id ,City.city_name]
class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.id ,Service.service_name]
class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.id]
class CountryAdmin(ModelView, model=Country):
    column_list = [Country.id ,Country.country_name]
