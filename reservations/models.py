from django.db import models
from django.utils import timezone
from users.models import User


class ReadingRoom(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    capacity = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Seat(models.Model):
    room = models.ForeignKey(ReadingRoom, on_delete=models.CASCADE, related_name='seats')
    seat_number = models.CharField(max_length=10)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('room', 'seat_number')

    def __str__(self):
        return f"{self.room.name} - Seat {self.seat_number}"

    def is_available_for(self, date, start_time, end_time):
        overlapping = self.bookings.filter(
            date=date,
            status='confirmed',
            start_time__lt=end_time,
            end_time__gt=start_time,
        )
        return not overlapping.exists()


class SeatBooking(models.Model):
    STATUS_CHOICES = (
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
        ('no_show', 'No Show'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='seat_bookings')
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE, related_name='bookings')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    booked_at = models.DateTimeField(default=timezone.now)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-date', 'start_time']

    def __str__(self):
        return f"{self.user.username} - {self.seat} on {self.date}"