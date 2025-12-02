from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .models import Hotel
from.views import (CountryViewSet, UserProfileViewSet,
                   CityListAPIView, CityDetailAPIView,
                   HotelListApiview, HotelDetailAPIView,
                   ServiceViewSet, HotelImageViewSet,
                   RoomViewSet, RoomImageViewSet,
                   ReviewViewSet, BookingViewSet)

router = DefaultRouter()
router.register('country', CountryViewSet)
router.register('city', UserProfileViewSet)
router.register('hotel', ServiceViewSet)
router.register('image', HotelImageViewSet)
router.register('room', RoomViewSet)
router.register('room_images', RoomImageViewSet)
router.register('reviews', ReviewViewSet)
router.register('booking', BookingViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('cities/', CityListAPIView.as_view()), name='city_list'),
    path('cities/<int:pk>/', CityDetailAPIView.as_view(), name='city_detail'),
    path('hotels/',HotelListApiview.as_view(), name='hotel_list'),
    path('hotels/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel_detail'),

]
