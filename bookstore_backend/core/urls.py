from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_stats),
    path('/', views.admin_stats),
]
