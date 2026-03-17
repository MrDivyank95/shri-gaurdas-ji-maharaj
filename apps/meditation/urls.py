from django.urls import path

from . import views

app_name = 'meditation'

urlpatterns = [
    path('', views.meditation_list, name='list'),
    path('<slug:slug>/', views.meditation_detail, name='detail'),
]
