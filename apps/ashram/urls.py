from django.urls import path

from . import views

app_name = 'ashram'

urlpatterns = [
    path('', views.ashram_home, name='home'),
    path('guru/<slug:slug>/', views.guru_detail, name='guru_detail'),
]
