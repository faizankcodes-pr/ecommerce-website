"""
Admin Panel Configuration
=========================
Registering a model here makes it manageable at /admin/
(add, edit, delete, search, filter — all built automatically by Django).
"""

from django.contrib import admin
from .models import Category, Product, Profile, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'category', 'stock', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured']
    search_fields = ['name', 'description']
    list_editable = ['price', 'stock', 'is_featured']


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'address']


class OrderItemInline(admin.TabularInline):
    """Lets you see/edit order items directly inside the Order admin page."""
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'price', 'quantity']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'full_name', 'status', 'created_at', 'total_amount']
    list_filter = ['status', 'created_at']
    list_editable = ['status']
    search_fields = ['full_name', 'user__username']
    inlines = [OrderItemInline]
