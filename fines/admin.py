from django.contrib import admin
from .models import Fine, FineSettings, Payment


@admin.register(Fine)
class FineAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'reason', 'status', 'issued_at')
    list_filter = ('status',)
    search_fields = ('user__username',)


@admin.register(FineSettings)
class FineSettingsAdmin(admin.ModelAdmin):
    list_display = ('fine_per_day', 'max_fine_amount', 'grace_period_days')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'fine', 'amount', 'payment_method', 'paid_at')
    list_filter = ('payment_method',)
