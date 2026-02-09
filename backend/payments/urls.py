"""
Payments app URLs
"""
from django.urls import path
from .views import (
    InitiatePaymentView, PaymentStatusView, SaveCardView,
    RefundView, InvoiceView, StripeWebhookView
)

app_name = 'payments'

urlpatterns = [
    path('initiate/', InitiatePaymentView.as_view(), name='initiate_payment'),
    path('status/<str:transaction_id>/', PaymentStatusView.as_view(), name='payment_status'),
    path('save-card/', SaveCardView.as_view(), name='save_card'),
    path('refund/', RefundView.as_view(), name='refund'),
    path('invoice/<str:order_id>/', InvoiceView.as_view(), name='invoice'),
    path('webhook/stripe/', StripeWebhookView.as_view(), name='stripe_webhook'),
]
