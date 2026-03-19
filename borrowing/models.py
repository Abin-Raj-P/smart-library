from django.db import models
from django.utils import timezone
from datetime import timedelta
from users.models import User
from catalog.models import Book, BookCopy


class BorrowRecord(models.Model):
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('returned', 'Returned'),
        ('overdue', 'Overdue'),
        ('lost', 'Lost'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='borrow_records')
    book_copy = models.ForeignKey(BookCopy, on_delete=models.CASCADE, related_name='borrow_records')
    borrow_date = models.DateTimeField(default=timezone.now)
    due_date = models.DateTimeField()
    return_date = models.DateTimeField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    issued_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='issued_records')
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-borrow_date']

    def __str__(self):
        return f"{self.user.username} - {self.book_copy.book.title}"

    def save(self, *args, **kwargs):
        if not self.due_date:
            self.due_date = timezone.now() + timedelta(days=14)
        super().save(*args, **kwargs)

    def is_overdue(self):
        if self.status == 'active' and timezone.now() > self.due_date:
            return True
        return False

    def days_overdue(self):
        if self.is_overdue():
            delta = timezone.now() - self.due_date
            return delta.days
        return 0


class BookReservation(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('ready', 'Ready for Pickup'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('expired', 'Expired'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reservations')
    reserved_at = models.DateTimeField(default=timezone.now)
    expiry_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-reserved_at']

    def __str__(self):
        return f"{self.user.username} reserved {self.book.title}"

    def save(self, *args, **kwargs):
        if not self.expiry_date:
            self.expiry_date = timezone.now() + timedelta(days=3)
        super().save(*args, **kwargs)