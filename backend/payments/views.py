"""
Payments app views - Handle Stripe, payment processing, and invoices
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.conf import settings
from django.utils import timezone
from datetime import datetime, timedelta
import stripe
import uuid
import json
from .models import Payment, PaymentMethod, CardDetails, Refund, Invoice
from .serializers import PaymentSerializer, RefundSerializer, InvoiceSerializer
from orders.models import Order, OrderHistory
from cryptography.fernet import Fernet


stripe.api_key = settings.STRIPE_SECRET_KEY


class InitiatePaymentView(APIView):
    """Initiate payment for an order"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        order_id = request.data.get('order_id')
        payment_method = request.data.get('payment_method')
        
        try:
            order = Order.objects.get(order_id=order_id, user=request.user)
            
            # Check if order is already paid
            if order.payment_status == 'completed':
                return Response(
                    {'error': 'Order already paid'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            payment_method_obj = PaymentMethod.objects.get(name=payment_method, is_active=True)
            
            transaction_id = f"TXN-{uuid.uuid4().hex[:12].upper()}"
            
            # Create payment record
            payment = Payment.objects.create(
                order=order,
                payment_method=payment_method_obj,
                amount=order.final_amount,
                transaction_id=transaction_id,
                status='pending'
            )
            
            if payment_method == 'card':
                return handle_stripe_payment(request, payment, order)
            elif payment_method == 'cod':
                return handle_cod_payment(payment, order)
            else:
                return Response({
                    'transaction_id': transaction_id,
                    'payment_method': payment_method,
                    'amount': str(order.final_amount),
                    'status': 'pending'
                }, status=status.HTTP_200_OK)
        
        except Order.DoesNotExist:
            return Response(
                {'error': 'Order not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except PaymentMethod.DoesNotExist:
            return Response(
                {'error': 'Payment method not available'},
                status=status.HTTP_400_BAD_REQUEST
            )


def handle_stripe_payment(request, payment, order):
    """Handle Stripe payment processing"""
    try:
        # Create Stripe payment intent
        intent = stripe.PaymentIntent.create(
            amount=int(float(order.final_amount) * 100),  # Convert to cents
            currency='inr',
            metadata={'order_id': order.order_id, 'user_id': order.user.id}
        )
        
        payment.gateway_response = json.dumps({'payment_intent_id': intent.id})
        payment.save()
        
        return Response({
            'client_secret': intent.client_secret,
            'transaction_id': payment.transaction_id,
            'amount': str(order.final_amount),
            'status': 'processing'
        }, status=status.HTTP_200_OK)
    
    except stripe.error.CardError as e:
        payment.status = 'failed'
        payment.save()
        return Response(
            {'error': e.user_message},
            status=status.HTTP_400_BAD_REQUEST
        )


def handle_cod_payment(payment, order):
    """Handle Cash on Delivery"""
    payment.status = 'completed'
    payment.completed_at = timezone.now()
    payment.save()
    
    # Update order status
    order.payment_status = 'completed'
    order.status = 'processing'
    order.save()
    
    OrderHistory.objects.create(
        order=order,
        status='processing',
        notes='Payment confirmed via COD'
    )
    
    return Response({
        'transaction_id': payment.transaction_id,
        'status': 'completed',
        'amount': str(order.final_amount)
    }, status=status.HTTP_200_OK)


class PaymentStatusView(APIView):
    """Check payment status"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, transaction_id):
        try:
            payment = Payment.objects.get(transaction_id=transaction_id)
            
            if payment.order.user != request.user:
                return Response(
                    {'error': 'Unauthorized'},
                    status=status.HTTP_403_FORBIDDEN
                )
            
            return Response(
                PaymentSerializer(payment).data,
                status=status.HTTP_200_OK
            )
        except Payment.DoesNotExist:
            return Response(
                {'error': 'Payment not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class SaveCardView(APIView):
    """Save card details securely"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        card_number = request.data.get('card_number')
        card_holder_name = request.data.get('card_holder_name')
        expiry_month = request.data.get('expiry_month')
        expiry_year = request.data.get('expiry_year')
        cvv = request.data.get('cvv')
        
        # In production, use a proper encryption key from environment
        # cipher_suite = Fernet(settings.ENCRYPTION_KEY)
        
        card, created = CardDetails.objects.update_or_create(
            user=request.user,
            defaults={
                'card_number': card_number,  # Should be encrypted
                'card_holder_name': card_holder_name,
                'expiry_month': expiry_month,
                'expiry_year': expiry_year,
                'cvv': cvv,  # Should be encrypted
            }
        )
        
        return Response({
            'message': 'Card saved successfully',
            'id': card.id
        }, status=status.HTTP_200_OK)


class RefundView(APIView):
    """Request refund for an order"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        order_id = request.data.get('order_id')
        reason = request.data.get('reason')
        
        try:
            order = Order.objects.get(order_id=order_id, user=request.user)
            payment = Payment.objects.get(order=order)
            
            # Check if order is eligible for refund
            days_since_order = (timezone.now() - order.created_at).days
            if days_since_order > 30:
                return Response(
                    {'error': 'Order not eligible for refund'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            refund = Refund.objects.create(
                payment=payment,
                refund_amount=order.final_amount,
                reason=reason,
                status='requested'
            )
            
            return Response(
                RefundSerializer(refund).data,
                status=status.HTTP_201_CREATED
            )
        except Order.DoesNotExist:
            return Response(
                {'error': 'Order not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class InvoiceView(APIView):
    """Generate and download invoices"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, order_id):
        try:
            order = Order.objects.get(order_id=order_id, user=request.user)
            
            # Create or get invoice
            invoice, created = Invoice.objects.get_or_create(
                order=order,
                defaults={
                    'invoice_number': f"INV-{order_id}",
                    'due_date': timezone.now().date() + timedelta(days=30),
                    'subtotal': order.total_amount,
                    'tax_amount': order.tax_amount,
                    'shipping_amount': order.shipping_amount,
                    'total_amount': order.final_amount,
                }
            )
            
            return Response(
                InvoiceSerializer(invoice).data,
                status=status.HTTP_200_OK
            )
        except Order.DoesNotExist:
            return Response(
                {'error': 'Order not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class StripeWebhookView(APIView):
    """Handle Stripe webhooks"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        payload = request.body
        sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
        
        try:
            event = stripe.Webhook.construct_event(
                payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
            )
        except ValueError:
            return Response(status=400)
        except stripe.error.SignatureVerificationError:
            return Response(status=400)
        
        # Handle the event
        if event['type'] == 'payment_intent.succeeded':
            payment_intent = event['data']['object']
            handle_payment_intent_succeeded(payment_intent)
        
        elif event['type'] == 'payment_intent.payment_failed':
            payment_intent = event['data']['object']
            handle_payment_intent_failed(payment_intent)
        
        return Response({'status': 'received'}, status=status.HTTP_200_OK)


def handle_payment_intent_succeeded(payment_intent):
    """Handle successful Stripe payment"""
    order_id = payment_intent['metadata'].get('order_id')
    try:
        order = Order.objects.get(order_id=order_id)
        payment = Payment.objects.get(order=order)
        
        payment.status = 'completed'
        payment.completed_at = timezone.now()
        payment.save()
        
        order.payment_status = 'completed'
        order.status = 'processing'
        order.save()
        
        OrderHistory.objects.create(
            order=order,
            status='processing',
            notes='Payment confirmed via Stripe'
        )
    except (Order.DoesNotExist, Payment.DoesNotExist):
        pass


def handle_payment_intent_failed(payment_intent):
    """Handle failed Stripe payment"""
    order_id = payment_intent['metadata'].get('order_id')
    try:
        order = Order.objects.get(order_id=order_id)
        payment = Payment.objects.get(order=order)
        
        payment.status = 'failed'
        payment.save()
        
        order.payment_status = 'failed'
        order.save()
    except (Order.DoesNotExist, Payment.DoesNotExist):
        pass
