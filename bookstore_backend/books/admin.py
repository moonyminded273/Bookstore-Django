from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'category', 'new_price', 'trending', 'created_at']
    list_filter = ['category', 'trending']
    search_fields = ['title', 'description']
