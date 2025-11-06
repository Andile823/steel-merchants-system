from django.contrib import admin
from .models import SteelProduct, Customer, Order

@admin.register(SteelProduct)
class SteelProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'product_type', 'size', 'stock_quantity', 'price_per_unit')
    search_fields = ('name', 'size')
    list_filter = ('product_type',)

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone')
    search_fields = ('name', 'phone', 'email')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'product', 'quantity', 'total_price')
    search_fields = ('customer__name', 'product__name')
    list_filter = ('customer','product')
