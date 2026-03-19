from django.db import models
from django.utils import timezone
from users.models import User


class Notification(models.Model):
    TYPE_CHOICES = (
        ('due_reminder', 'Due Date Reminder'),
        ('overdue_alert', 'Overdue Alert'),
        ('fine_notice', 'Fine Notice'),
        ('reservation_ready', 'Reservation Ready'),
        ('booking_confirmed', 'Booking Confirmed'),
        ('general', 'General'),
    )

    STATUS_CHOICES = (
        ('unread', 'Unread'),
        ('read', 'Read'),
        ('sent', 'Sent'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=255)
    message = models.TextField()
    notification_type = models.CharField(max_length=30, choices=TYPE_CHOICES, default='general')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='unread')
    created_at = models.DateTimeField(default=timezone.now)
    read_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.notification_type} for {self.user.username}"

    def mark_read(self):
        self.status = 'read'
        self.read_at = timezone.now()
        self.save()