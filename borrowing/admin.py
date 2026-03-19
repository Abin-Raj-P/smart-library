from django.contrib import admin
from .models import BorrowRecord, BookReservation


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'book_copy', 'borrow_date', 'due_date', 'status')
    list_filter = ('status',)
    search_fields = ('user__username', 'book_copy__book__title')


@admin.register(BookReservation)
class BookReservationAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'reserved_at', 'status')
    list_filter = ('status',)
    search_fields = ('user__username', 'book__title')