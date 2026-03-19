from django.contrib import admin
from .models import ReadingRoom, Seat, SeatBooking


@admin.register(ReadingRoom)
class ReadingRoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity', 'is_active')
    list_filter = ('is_active',)


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('room', 'seat_number', 'is_active')
    list_filter = ('room', 'is_active')


@admin.register(SeatBooking)
class SeatBookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'seat', 'date', 'start_time', 'end_time', 'status')
    list_filter = ('status', 'date')
    search_fields = ('user__username',)