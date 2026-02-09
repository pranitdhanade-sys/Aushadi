"""
Payments app models - Handle payment processing and transactions
"""
from django.db import models
from django.contrib.auth.models import User
from orders.models import Order
from cryptography.fernet import Fernet
import os


class PaymentMethod(models.Model):
    """Payment methods available in the store"""
    
    PAYMENT_TYPES = [
        ('card', 'Credit/Debit Card'),
        ('upi', 'UPI'),
        ('wallet', 'Digital Wallet'),
        ('net_banking', 'Net Banking'),
        ('cod', 'Cash on Delivery'),
    ]
    
    name = models.CharField(max_length=100, choices=PAYMENT_TYPES, unique=True)
    is_active = models.BooleanField(default=True)
    commission_percentage = models.FloatField(default=0)
    
    def __str__(self):
        return self.get_name_display()


class Payment(models.Model):
    """Payment transactions"""
    
    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]
    
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='payment')
    payment_method = models.ForeignKey(PaymentMethod, on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_id = models.CharField(max_length=100, unique=True)
    status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='pending')
    
    # Payment gateway details (encrypted)
    gateway_response = models.TextField(encrypted=False)  # We'll encrypt in code
    
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Payment for {self.order.order_id}"


class CardDetails(models.Model):
    """Encrypted card details for saved cards"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='saved_card')
    
    # Encrypted fields
    card_number = models.CharField(max_length=255)  # Encrypted
    card_holder_name = models.CharField(max_length=255)  # Encrypted
    expiry_month = models.CharField(max_length=255)  # Encrypted
    expiry_year = models.CharField(max_length=255)  # Encrypted
    cvv = models.CharField(max_length=255)  # Encrypted
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Card for {self.user.username}"


class Refund(models.Model):
    """Refund requests and tracking"""
    
    REFUND_STATUS = [
        ('requested', 'Requested'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('processed', 'Processed'),
    ]
    
    payment = models.ForeignKey(Payment, on_delete=models.CASCADE, related_name='refunds')
    refund_amount = models.DecimalField(max_digits=10, decimal_places=2)
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=REFUND_STATUS, default='requested')
    notes = models.TextField(blank=True)
    
    requested_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    processed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"Refund for {self.payment.order.order_id}"


class Invoice(models.Model):
    """Order invoices"""
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='invoice')
    invoice_number = models.CharField(max_length=50, unique=True)
    invoice_date = models.DateField(auto_now_add=True)
    due_date = models.DateField()
    
    # Amounts
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2)
    shipping_amount = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Invoice file
    pdf_file = models.FileField(upload_to='invoices/', null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Invoice {self.invoice_number}"
