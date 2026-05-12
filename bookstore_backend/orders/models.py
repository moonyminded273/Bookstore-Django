from django.db import models


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    # Address fields
    address_city = models.CharField(max_length=100)
    address_country = models.CharField(max_length=100)
    address_state = models.CharField(max_length=100, blank=True, default='')
    address_zipcode = models.CharField(max_length=20)

    # Product IDs as comma-separated string (matches frontend sending list of _id)
    product_ids = models.TextField()  # stored as JSON string

    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Order #{self.id} by {self.email}"
