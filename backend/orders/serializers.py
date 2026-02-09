"""
Orders app serializers
"""
from rest_framework import serializers
from .models import Cart, CartItem, Order, OrderItem, OrderHistory, WishList
from medications.serializers import MedicineSerializer


class CartItemSerializer(serializers.ModelSerializer):
    medicine_details = MedicineSerializer(source='medicine', read_only=True)
    total = serializers.SerializerMethodField()
    
    class Meta:
        model = CartItem
        fields = ['id', 'medicine', 'medicine_details', 'quantity', 'price', 'total']
    
    def get_total(self, obj):
        return obj.get_total()


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    items_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Cart
        fields = ['id', 'items', 'total_price', 'items_count', 'updated_at']
    
    def get_total_price(self, obj):
        return obj.get_total()
    
    def get_items_count(self, obj):
        return obj.get_items_count()


class OrderItemSerializer(serializers.ModelSerializer):
    medicine_name = serializers.CharField(source='medicine.name', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'medicine', 'medicine_name', 'quantity', 'price', 'dosage_recommendation']


class OrderHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderHistory
        fields = ['id', 'status', 'notes', 'changed_at', 'changed_by']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    history = OrderHistorySerializer(many=True, read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'order_id', 'user', 'delivery_address', 'delivery_city',
            'delivery_state', 'delivery_pincode', 'total_amount', 'discount_amount',
            'tax_amount', 'shipping_amount', 'final_amount', 'status', 'payment_status',
            'tracking_number', 'estimated_delivery', 'created_at', 'items', 'history'
        ]


class CreateOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = [
            'delivery_address', 'delivery_city', 'delivery_state',
            'delivery_pincode', 'delivery_phone'
        ]


class WishlistSerializer(serializers.ModelSerializer):
    medicines = MedicineSerializer(many=True, read_only=True)
    
    class Meta:
        model = WishList
        fields = ['id', 'medicines']
