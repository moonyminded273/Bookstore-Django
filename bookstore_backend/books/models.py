from django.db import models


class Book(models.Model):
    CATEGORY_CHOICES = [
        ('business', 'Business'),
        ('technology', 'Technology'),
        ('fiction', 'Fiction'),
        ('horror', 'Horror'),
        ('adventure', 'Adventure'),
        ('marketing', 'Marketing'),
        ('books', 'Books'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default='')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    trending = models.BooleanField(default=False)
    cover_image = models.CharField(max_length=255, blank=True, default='')
    cover_image_file = models.ImageField(upload_to='covers/', blank=True, null=True)
    old_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    new_price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def is_in_stock(self):
        return self.stock > 0