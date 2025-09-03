from django.urls import path
from .views import checkoutView, success_view

urlpatterns = [
    path('checkout/<int:pk>/', checkoutView, name='checkout'), 
    path('esewa/success/', success_view, name='success'),
]