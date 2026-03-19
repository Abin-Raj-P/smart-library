from django.urls import path
from . import views

app_name = 'analytics'

urlpatterns = [
    path('dashboard/', views.analytics_dashboard_view, name='dashboard'),
    path('api/borrow-stats/', views.borrow_stats_api, name='borrow_stats'),
    path('api/popular-books/', views.popular_books_api, name='popular_books'),
]