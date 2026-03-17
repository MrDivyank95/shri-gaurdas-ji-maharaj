from django.urls import path

from . import views

app_name = 'bhajan'

urlpatterns = [
    path('', views.bhajan_list, name='list'),
    path('<slug:slug>/', views.bhajan_detail, name='detail'),
]
