from django.urls import path
from . import views

app_name = 'reservations'

urlpatterns = [
    path('', views.seat_map_view, name='seat_map'),
    path('book/', views.book_seat_view, name='book_seat'),
    path('my-bookings/', views.my_bookings_view, name='my_bookings'),
    path('cancel/<int:pk>/', views.cancel_booking_view, name='cancel_booking'),
]