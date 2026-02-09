"""
Orders app views - Cart, orders, and wishlist management
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import datetime, timedelta
import uuid
from .models import Cart, CartItem, Order, OrderItem, OrderHistory, WishList
from .serializers import (
    CartSerializer, CartItemSerializer, OrderSerializer,
    CreateOrderSerializer, WishlistSerializer
)
from medications.models import Medicine
from users.models import UserProfile


class CartView(APIView):
    """Get or create user cart"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request):
        try:
            cart = Cart.objects.get(user=request.user)
            cart.items.all().delete()
            return Response(
                {'message': 'Cart cleared'},
                status=status.HTTP_200_OK
            )
        except Cart.DoesNotExist:
            return Response(
                {'error': 'Cart not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class CartItemView(APIView):
    """Add, update, or remove items from cart"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        
        medicine_id = request.data.get('medicine_id')
        quantity = request.data.get('quantity', 1)
        
        try:
            medicine = Medicine.objects.get(id=medicine_id)
            
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                medicine=medicine,
                defaults={'quantity': quantity, 'price': medicine.discounted_price}
            )
            
            if not created:
                cart_item.quantity = quantity
                cart_item.save()
            
            return Response(
                CartItemSerializer(cart_item).data,
                status=status.HTTP_201_CREATED
            )
        except Medicine.DoesNotExist:
            return Response(
                {'error': 'Medicine not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    def delete(self, request):
        cart_item_id = request.data.get('cart_item_id')
        
        try:
            cart_item = CartItem.objects.get(id=cart_item_id, cart__user=request.user)
            cart_item.delete()
            return Response(
                {'message': 'Item removed from cart'},
                status=status.HTTP_200_OK
            )
        except CartItem.DoesNotExist:
            return Response(
                {'error': 'Cart item not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class OrderCreateView(APIView):
    """Create a new order from cart"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = CreateOrderSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            cart = Cart.objects.get(user=request.user)
            
            if not cart.items.exists():
                return Response(
                    {'error': 'Cart is empty'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Calculate totals
            total_amount = cart.get_total()
            discount_amount = sum(
                (item.medicine.price - item.medicine.discounted_price) * item.quantity
                for item in cart.items.all()
            )
            tax_amount = total_amount * 0.05  # 5% tax
            shipping_amount = 50.00  # Fixed shipping
            final_amount = total_amount + tax_amount + shipping_amount
            
            # Create order
            order = Order.objects.create(
                order_id=f"ORD-{uuid.uuid4().hex[:8].upper()}",
                user=request.user,
                user_profile=request.user.profile,
                delivery_address=serializer.validated_data['delivery_address'],
                delivery_city=serializer.validated_data['delivery_city'],
                delivery_state=serializer.validated_data['delivery_state'],
                delivery_pincode=serializer.validated_data['delivery_pincode'],
                delivery_phone=serializer.validated_data['delivery_phone'],
                total_amount=total_amount,
                discount_amount=discount_amount,
                tax_amount=tax_amount,
                shipping_amount=shipping_amount,
                final_amount=final_amount,
                estimated_delivery=timezone.now() + timedelta(days=3)
            )
            
            # Add items to order
            for item in cart.items.all():
                age_group = request.user.profile.age_group
                dosage_field = f'{age_group}_dosage'
                dosage = getattr(item.medicine, dosage_field, '')
                
                OrderItem.objects.create(
                    order=order,
                    medicine=item.medicine,
                    quantity=item.quantity,
                    price=item.price,
                    dosage_recommendation=dosage
                )
            
            # Clear cart
            cart.items.all().delete()
            
            # Log order creation
            OrderHistory.objects.create(
                order=order,
                status='pending',
                notes='Order created'
            )
            
            return Response(
                OrderSerializer(order).data,
                status=status.HTTP_201_CREATED
            )
        except Cart.DoesNotExist:
            return Response(
                {'error': 'Cart not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class OrderListView(APIView):
    """Get user's orders"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        orders = Order.objects.filter(user=request.user)
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class OrderDetailView(APIView):
    """Get order details"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, order_id):
        try:
            order = Order.objects.get(order_id=order_id, user=request.user)
            serializer = OrderSerializer(order)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Order.DoesNotExist:
            return Response(
                {'error': 'Order not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class OrderStatusView(APIView):
    """Get order status and tracking"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, order_id):
        try:
            order = Order.objects.get(order_id=order_id, user=request.user)
            return Response({
                'order_id': order.order_id,
                'status': order.status,
                'payment_status': order.payment_status,
                'tracking_number': order.tracking_number,
                'estimated_delivery': order.estimated_delivery,
                'updated_at': order.updated_at
            }, status=status.HTTP_200_OK)
        except Order.DoesNotExist:
            return Response(
                {'error': 'Order not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class WishlistView(APIView):
    """Manage wishlist"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        wishlist, _ = WishList.objects.get_or_create(user=request.user)
        serializer = WishlistSerializer(wishlist)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        medicine_id = request.data.get('medicine_id')
        action = request.data.get('action', 'add')  # add or remove
        
        try:
            medicine = Medicine.objects.get(id=medicine_id)
            wishlist, _ = WishList.objects.get_or_create(user=request.user)
            
            if action == 'add':
                wishlist.medicines.add(medicine)
                message = 'Added to wishlist'
            else:
                wishlist.medicines.remove(medicine)
                message = 'Removed from wishlist'
            
            return Response(
                {'message': message},
                status=status.HTTP_200_OK
            )
        except Medicine.DoesNotExist:
            return Response(
                {'error': 'Medicine not found'},
                status=status.HTTP_404_NOT_FOUND
            )
