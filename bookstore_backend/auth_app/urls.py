from django.urls import path
from . import views

urlpatterns = [
    # POST /api/auth/admin   (AdminLogin.jsx posts here without trailing slash)
    path('admin', views.admin_login),
    path('admin/', views.admin_login),
]
