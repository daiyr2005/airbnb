from django.urls import path, include
from rest_framework import routers
from .views import *

# создаём роутер
router = routers.SimpleRouter()
router.register(r'bookings', BookingViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'city', CityListViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('user/', UserListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserDetailAPIView.as_view(), name='user_detail'),
    path('hotel/', PropertyListAPIView.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', PropertyDetailAPIView.as_view(), name='hotel_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
]