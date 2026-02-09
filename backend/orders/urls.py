"""
Orders app URLs
"""
from django.urls import path
from .views import (
    CartView, CartItemView, OrderCreateView, OrderListView,
    OrderDetailView, OrderStatusView, WishlistView
)

app_name = 'orders'

urlpatterns = [
    path('cart/', CartView.as_view(), name='cart'),
    path('cart-item/', CartItemView.as_view(), name='cart_item'),
    path('create/', OrderCreateView.as_view(), name='create_order'),
    path('list/', OrderListView.as_view(), name='order_list'),
    path('<str:order_id>/', OrderDetailView.as_view(), name='order_detail'),
    path('<str:order_id>/status/', OrderStatusView.as_view(), name='order_status'),
    path('wishlist/', WishlistView.as_view(), name='wishlist'),
]
