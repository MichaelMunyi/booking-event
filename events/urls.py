from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('booking-success/', views.booking_success, name='booking_success'),
    path('book/', views.book_event, name='book_event')
]
