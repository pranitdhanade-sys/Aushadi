from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem, OrderHistory, WishList

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['medicine', 'cart', 'quantity', 'price']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_id', 'user', 'status', 'payment_status', 'final_amount', 'created_at']
    search_fields = ['order_id', 'user__username']
    list_filter = ['status', 'payment_status', 'created_at']

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'medicine', 'quantity', 'price']

@admin.register(OrderHistory)
class OrderHistoryAdmin(admin.ModelAdmin):
    list_display = ['order', 'status', 'changed_at', 'changed_by']

@admin.register(WishList)
class WishListAdmin(admin.ModelAdmin):
    list_display = ['user']
