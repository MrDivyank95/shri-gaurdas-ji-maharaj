from django.urls import path

from . import views

app_name = 'donate'

urlpatterns = [
    path('', views.donate_home, name='home'),
    path('success/', views.donate_success, name='success'),
]
