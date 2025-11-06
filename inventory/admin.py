from django.contrib import admin
from .models import Supplier, Product

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact', 'address')
    search_fields = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'size', 'price', 'quantity', 'supplier', 'created_at')
    list_filter = ('category', 'supplier')
    search_fields = ('name', 'size', 'barcode')

