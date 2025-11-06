from django.db import models

class Supplier(models.Model):
    """
    A supplier who provides steel products.
    """
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=50, blank=True, null=True)
    address = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    """
    A steel product (rectangular tube, round bar, etc.).
    """
    CATEGORY_RECT = 'Rectangular Tube'
    CATEGORY_SQUARE = 'Square Tube'
    CATEGORY_FLAT = 'Flat Bar'
    CATEGORY_FX = 'FX'
    CATEGORY_F7 = 'F7'
    CATEGORY_DEFORMED = 'Deformed Bar'
    CATEGORY_ROUND = 'Round Bar'

    CATEGORY_CHOICES = [
        (CATEGORY_RECT, 'Rectangular Tube'),
        (CATEGORY_SQUARE, 'Square Tube'),
        (CATEGORY_FLAT, 'Flat Bar'),
        (CATEGORY_FX, 'FX'),
        (CATEGORY_F7, 'F7'),
        (CATEGORY_DEFORMED, 'Deformed Bar'),
        (CATEGORY_ROUND, 'Round Bar'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    size = models.CharField(max_length=50, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    barcode = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.size})"

