from django.urls import path
from . import views

app_name = 'borrowing'

urlpatterns = [
    path('', views.borrow_list_view, name='borrow_list'),
    path('issue/', views.issue_book_view, name='issue_book'),
    path('return/<int:pk>/', views.return_book_view, name='return_book'),
    path('history/', views.borrow_history_view, name='borrow_history'),
    path('copies/', views.book_copies_view, name='book_copies'),
    path('qr/<int:copy_id>/', views.generate_qr_view, name='generate_qr'),
    path('qr-scan/', views.qr_scan_view, name='qr_scan'),
]