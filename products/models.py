from django.db import models
from django.conf import settings

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Keyboard', 'Keyboard'),
        ('Mouse', 'Mouse'),
        ('Monitor', 'Monitor'),
        # ('Accessory', 'Accessory'),
        ('GPU', 'GPU'),          # Add this
        ('RAM', 'RAM'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()        
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Keyboard')
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    # NEW: This property makes it easy to show Rs. everywhere in your project
    @property
    def formatted_price(self):
        return f"Rs. {self.price:,}"