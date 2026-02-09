from django.contrib import admin
from .models import Payment, PaymentMethod, CardDetails, Refund, Invoice

@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'commission_percentage']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['transaction_id', 'order', 'amount', 'status', 'payment_method', 'created_at']
    list_filter = ['status', 'payment_method', 'created_at']

@admin.register(CardDetails)
class CardDetailsAdmin(admin.ModelAdmin):
    list_display = ['user', 'card_holder_name', 'created_at']

@admin.register(Refund)
class RefundAdmin(admin.ModelAdmin):
    list_display = ['payment', 'refund_amount', 'status', 'requested_at']
    list_filter = ['status', 'requested_at']

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'order', 'invoice_date', 'total_amount']
