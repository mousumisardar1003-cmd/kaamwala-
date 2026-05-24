from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('services-page/', views.services_page, name='services_page'),
    path('how-it-works/', views.how_it_works, name='how_it_works'),
    path('firebase-login/', views.firebase_login, name='firebase_login'),
]