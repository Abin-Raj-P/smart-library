from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Book, Category, Author
from .forms import BookForm


def home_view(request):
    featured_books = Book.objects.filter(available_copies__gt=0).order_by('-created_at')[:8]
    categories = Category.objects.all()
    total_books = Book.objects.count()
    available_books = Book.objects.filter(available_copies__gt=0).count()
    context = {
        'featured_books': featured_books,
        'categories': categories,
        'total_books': total_books,
        'available_books': available_books,
    }
    return render(request, 'catalog/home.html', context)


def book_list_view(request):
    books = Book.objects.all()
    categories = Category.objects.all()
    category_filter = request.GET.get('category')
    type_filter = request.GET.get('type')
    if category_filter:
        books = books.filter(category__id=category_filter)
    if type_filter:
        books = books.filter(resource_type=type_filter)
    context = {
        'books': books,
        'categories': categories,
        'selected_category': category_filter,
        'selected_type': type_filter,
    }
    return render(request, 'catalog/book_list.html', context)


def book_detail_view(request, slug):
    book = get_object_or_404(Book, slug=slug)
    related_books = Book.objects.filter(
        category=book.category
    ).exclude(id=book.id)[:4]
    context = {
        'book': book,
        'related_books': related_books,
    }
    return render(request, 'catalog/book_detail.html', context)


@login_required
def add_book_view(request):
    if request.user.role not in ('librarian', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('catalog:book_list')
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book added successfully!')
            return redirect('catalog:book_list')
    else:
        form = BookForm()
    return render(request, 'catalog/add_book.html', {'form': form})


@login_required
def edit_book_view(request, slug):
    if request.user.role not in ('librarian', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('catalog:book_list')
    book = get_object_or_404(Book, slug=slug)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('catalog:book_detail', slug=book.slug)
    else:
        form = BookForm(instance=book)
    return render(request, 'catalog/edit_book.html', {'form': form, 'book': book})


@login_required
def delete_book_view(request, slug):
    if request.user.role != 'admin':
        messages.error(request, 'Access denied.')
        return redirect('catalog:book_list')
    book = get_object_or_404(Book, slug=slug)
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted successfully!')
        return redirect('catalog:book_list')
    return render(request, 'catalog/delete_book.html', {'book': book})


def search_view(request):
    query = request.GET.get('q', '')
    books = Book.objects.filter(
        Q(title__icontains=query) |
        Q(authors__first_name__icontains=query) |
        Q(authors__last_name__icontains=query) |
        Q(isbn__icontains=query) |
        Q(tags__icontains=query) |
        Q(description__icontains=query)
    ).distinct() if query else Book.objects.none()
    return render(request, 'catalog/search.html', {'books': books, 'query': query})


def category_list_view(request):
    categories = Category.objects.all()
    return render(request, 'catalog/category_list.html', {'categories': categories})


@login_required
def recommendations_view(request):
    user = request.user
    borrowed_books = user.borrow_records.values_list('book_copy__book__category', flat=True)
    recommended = Book.objects.filter(
        category__in=borrowed_books,
        available_copies__gt=0
    ).exclude(
        copies__borrow_records__user=user
    ).distinct()[:8]
    if not recommended:
        recommended = Book.objects.filter(available_copies__gt=0).order_by('-created_at')[:8]
    return render(request, 'catalog/recommendations.html', {'books': recommended})

from django.http import FileResponse, Http404
import os

@login_required
def download_book_view(request, slug):
    book = get_object_or_404(Book, slug=slug)
    if not book.digital_file:
        messages.error(request, 'No digital file available for this book.')
        return redirect('catalog:book_detail', slug=slug)
    file_path = book.digital_file.path
    if not os.path.exists(file_path):
        raise Http404("File not found.")
    response = FileResponse(
        open(file_path, 'rb'),
        content_type='application/pdf'
    )
    response['Content-Disposition'] = f'inline; filename="{book.title}.pdf"'
    return response