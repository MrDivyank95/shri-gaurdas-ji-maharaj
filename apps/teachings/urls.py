from django.urls import path

from . import views

app_name = 'teachings'

urlpatterns = [
    path('', views.teaching_list, name='list'),
    path('<slug:slug>/', views.teaching_detail, name='detail'),
]
