from django.urls import path
from . import views

urlpatterns = [
    # GET  /api/books/
    path('', views.get_all_books),

    # POST /api/books/create-book   (no trailing slash — frontend sends it this way)
    path('create-book', views.create_book),
    path('create-book/', views.create_book),

    # PUT  /api/books/edit/<id>
    path('edit/<int:pk>', views.update_book),
    path('edit/<int:pk>/', views.update_book),

    # GET + DELETE  /api/books/<id>
    path('<int:pk>', views.book_detail),
    path('<int:pk>/', views.book_detail),
]
