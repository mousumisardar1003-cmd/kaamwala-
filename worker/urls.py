from django.urls import path
from . import views

urlpatterns = [
    path('join-worker/', views.join_worker, name='join_worker'),
    path('book/<int:id>/', views.book_worker, name='book_worker'),
    path('success/', views.success, name='success'),
    path('payment/', views.payment, name='payment'),
]