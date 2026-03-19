from django.db import models
from django.utils import timezone
from users.models import User
from borrowing.models import BorrowRecord


class Fine(models.Model):
    STATUS_CHOICES = (
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
        ('waived', 'Waived'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='fines')
    borrow_record = models.OneToOneField(BorrowRecord, on_delete=models.CASCADE, related_name='fine')
    amount = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    reason = models.CharField(max_length=255, default='Overdue book')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='unpaid')
    issued_at = models.DateTimeField(default=timezone.now)
    paid_at = models.DateTimeField(blank=True, null=True)
    waived_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='waived_fines')
    notes = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-issued_at']

    def __str__(self):
        return f"Fine for {self.user.username} - ₹{self.amount}"

    def mark_paid(self):
        self.status = 'paid'
        self.paid_at = timezone.now()
        self.save()


class FineSettings(models.Model):
    fine_per_day = models.DecimalField(max_digits=5, decimal_places=2, default=2.00)
    max_fine_amount = models.DecimalField(max_digits=8, decimal_places=2, default=500.00)
    grace_period_days = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Fine Settings'

    def __str__(self):
        return f"Fine: ₹{self.fine_per_day}/day | Max: ₹{self.max_fine_amount}"
    

class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = (
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('upi', 'UPI'),
        ('wallet', 'Library Wallet'),
    )

    fine = models.OneToOneField(Fine, on_delete=models.CASCADE, related_name='payment')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    paid_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Payment of ₹{self.amount} by {self.user.username}"