from django.contrib import admin
from .models import Category, Author, Book, BookCopy


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'created_at')
    search_fields = ('first_name', 'last_name')


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'resource_type', 'category', 'available_copies', 'total_copies')
    list_filter = ('resource_type', 'category', 'language')
    search_fields = ('title', 'isbn', 'tags')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(BookCopy)
class BookCopyAdmin(admin.ModelAdmin):
    list_display = ('book', 'copy_number', 'status')
    list_filter = ('status',)
