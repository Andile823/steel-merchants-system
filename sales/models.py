from django.db import models
from inventory.models import Product
from users.models import User
from inventory.models import Supplier

class Customer(models.Model):

    """
    Represents a customer who buys steel products.
    """

    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.name
    
class Sale(models.Model):
    """
    Represents a single sale transaction
    """

    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50, default="Cash")
    cashier = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Sale #{self.id} - {self.date.strftime('%Y-%m-%d %H:%M')}"
    
class SaleItem(models.Model):
    """
    Represents a single product in a sale
    """

    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def subtotal(self):
        """
        Returns total price for this line item: quantity * unit price
        """
        return self.quantity * self.price
    
    def __str__(self):
        return f"{self.quantity} x {self.product.name}"



