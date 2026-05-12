"""
Run this once after migrations to seed the database with sample books.
Usage: python seed.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore.settings')
django.setup()

from books.models import Book

BOOKS = [
    {"title": "How to Grow Your Online Store", "description": "Learn the best strategies to grow your online store in today's competitive market.", "category": "business", "trending": True, "cover_image": "book-1.png", "old_price": 29.99, "new_price": 19.99},
    {"title": "Top 10 Fiction Books This Year", "description": "A curated list of the best fiction books that are trending this year.", "category": "fiction", "trending": True, "cover_image": "book-2.png", "old_price": 24.99, "new_price": 14.99},
    {"title": "Mastering SEO in 2024", "description": "Tips and tricks to boost your SEO and rank higher on search engines.", "category": "technology", "trending": True, "cover_image": "book-3.png", "old_price": 39.99, "new_price": 29.99},
    {"title": "Best eCommerce Platforms", "description": "A comprehensive guide on choosing the best eCommerce platforms for 2024.", "category": "business", "trending": False, "cover_image": "book-4.png", "old_price": 49.99, "new_price": 39.99},
    {"title": "Non-Fiction Reads You Must Try", "description": "Our top picks for non-fiction books to add to your reading list.", "category": "books", "trending": True, "cover_image": "book-5.png", "old_price": 19.99, "new_price": 9.99},
    {"title": "Ultimate Guide to Digital Marketing", "description": "A complete guide to digital marketing strategies for 2024.", "category": "other", "trending": False, "cover_image": "book-6.png", "old_price": 44.99, "new_price": 34.99},
    {"title": "The Art of Fiction Writing", "description": "Master the craft of writing compelling fiction with these expert tips.", "category": "fiction", "trending": True, "cover_image": "book-7.png", "old_price": 34.99, "new_price": 24.99},
    {"title": "Python for Data Science", "description": "A hands-on guide to using Python for data analysis and machine learning.", "category": "technology", "trending": True, "cover_image": "book-8.png", "old_price": 54.99, "new_price": 44.99},
    {"title": "Horror Stories Collection", "description": "A chilling collection of short horror stories to keep you up at night.", "category": "horror", "trending": False, "cover_image": "book-9.png", "old_price": 22.99, "new_price": 12.99},
    {"title": "Adventure Tales from Around the World", "description": "Epic adventure stories from every corner of the globe.", "category": "adventure", "trending": True, "cover_image": "book-10.png", "old_price": 27.99, "new_price": 17.99},
    {"title": "Rich Dad Poor Dad", "description": "What the rich teach their kids about money that the poor and middle class do not.", "category": "business", "trending": True, "cover_image": "rich dad.jpg", "old_price": 19.99, "new_price": 12.99},
    {"title": "Girl Stop Apologizing", "description": "A shame-free plan for embracing and achieving your goals.", "category": "other", "trending": False, "cover_image": "girl-stop.png", "old_price": 24.99, "new_price": 16.99},
]

if Book.objects.exists():
    print("Books already seeded. Skipping.")
else:
    for b in BOOKS:
        Book.objects.create(**b)
    print(f"✅ Seeded {len(BOOKS)} books successfully.")
