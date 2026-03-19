from django.urls import path
from . import views

app_name = 'catalog'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('books/', views.book_list_view, name='book_list'),
    path('books/<slug:slug>/', views.book_detail_view, name='book_detail'),
    path('books/add/', views.add_book_view, name='add_book'),
    path('books/<slug:slug>/edit/', views.edit_book_view, name='edit_book'),
    path('books/<slug:slug>/delete/', views.delete_book_view, name='delete_book'),
    path('categories/', views.category_list_view, name='category_list'),
    path('search/', views.search_view, name='search'),
    path('recommendations/', views.recommendations_view, name='recommendations'),
    path('books/<slug:slug>/download/', views.download_book_view, name='download_book'),
]