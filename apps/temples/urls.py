from django.urls import path

from . import views

app_name = 'temples'

urlpatterns = [
    path('', views.temple_list, name='list'),
    path('<slug:slug>/', views.temple_detail, name='detail'),
]
