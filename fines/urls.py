from django.urls import path
from . import views

app_name = 'fines'

urlpatterns = [
    path('', views.fine_list_view, name='fine_list'),
    path('<int:pk>/pay/', views.pay_fine_view, name='pay_fine'),
    path('<int:pk>/receipt/', views.payment_receipt_view, name='payment_receipt'),
    path('<int:pk>/waive/', views.waive_fine_view, name='waive_fine'),
]