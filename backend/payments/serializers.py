"""
Payments app serializers
"""
from rest_framework import serializers
from .models import Payment, CardDetails, Refund, Invoice


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id', 'order', 'payment_method', 'amount', 'transaction_id', 'status', 'created_at']


class CardDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CardDetails
        fields = ['id', 'card_holder_name', 'expiry_month', 'expiry_year']
    
    def create(self, validated_data):
        # Here we would encrypt the card details
        return super().create(validated_data)


class RefundSerializer(serializers.ModelSerializer):
    class Meta:
        model = Refund
        fields = ['id', 'payment', 'refund_amount', 'reason', 'status', 'requested_at']


class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = ['id', 'order', 'invoice_number', 'invoice_date', 'total_amount', 'pdf_file']


class InitiatePaymentSerializer(serializers.Serializer):
    order_id = serializers.CharField()
    payment_method = serializers.CharField()
    card_details = CardDetailsSerializer(required=False)
