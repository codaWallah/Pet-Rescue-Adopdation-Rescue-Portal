# mainapp/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    
    
    path('register/', views.register_request, name='register'),
    path('login/', views.login_request, name='login'),
    path('logout/', views.logout_request, name='logout'),

    
    path('report/', views.report_pet, name='report_pet'),
    path('search/', views.search, name='search'),
    path('rescue-adopted/', views.rescue_adopted, name='rescue_adopted'),
]