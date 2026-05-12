from django.urls import path
from . import views

urlpatterns = [
    # POST /api/orders/
    path('', views.create_order),

    # GET  /api/orders/all
    path('all', views.get_all_orders),
    path('all/', views.get_all_orders),

    # GET  /api/orders/email/<email>
    path('email/<str:email>', views.get_orders_by_email),
    path('email/<str:email>/', views.get_orders_by_email),
]
