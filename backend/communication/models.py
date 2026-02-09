"""
Communication app models - SMS, WhatsApp, Email notifications
"""
from django.db import models
from django.contrib.auth.models import User
from orders.models import Order


class NotificationPreference(models.Model):
    """User notification preferences"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='notification_preference')
    
    # Notification channels
    email_notifications = models.BooleanField(default=True)
    sms_notifications = models.BooleanField(default=True)
    whatsapp_notifications = models.BooleanField(default=True)
    
    # Notification types
    order_updates = models.BooleanField(default=True)
    promotional = models.BooleanField(default=False)
    health_tips = models.BooleanField(default=True)
    inventory_alerts = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Preferences for {self.user.username}"


class Email(models.Model):
    """Email records"""
    
    EMAIL_TYPES = [
        ('registration', 'Registration Confirmation'),
        ('password_reset', 'Password Reset'),
        ('order_confirmation', 'Order Confirmation'),
        ('order_shipped', 'Order Shipped'),
        ('order_delivered', 'Order Delivered'),
        ('payment_confirmation', 'Payment Confirmation'),
        ('promotional', 'Promotional'),
        ('health_tip', 'Health Tip'),
    ]
    
    recipient = models.EmailField()
    subject = models.CharField(max_length=255)
    body = models.TextField()
    email_type = models.CharField(max_length=50, choices=EMAIL_TYPES)
    
    related_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    related_order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, blank=True)
    
    is_sent = models.BooleanField(default=False)
    sent_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Email to {self.recipient} - {self.subject}"


class SMS(models.Model):
    """SMS records"""
    
    SMS_TYPES = [
        ('order_status', 'Order Status Update'),
        ('otp', 'OTP Verification'),
        ('promotional', 'Promotional Message'),
        ('appointment', 'Appointment Reminder'),
        ('payment', 'Payment Confirmation'),
    ]
    
    phone_number = models.CharField(max_length=15)
    message = models.CharField(max_length=160)
    sms_type = models.CharField(max_length=50, choices=SMS_TYPES)
    
    related_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    related_order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, blank=True)
    
    twilio_sid = models.CharField(max_length=100, blank=True)
    is_sent = models.BooleanField(default=False)
    sent_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"SMS to {self.phone_number}"


class WhatsAppMessage(models.Model):
    """WhatsApp message records"""
    
    WHATSAPP_TYPES = [
        ('order_update', 'Order Update'),
        ('prescription_reminder', 'Prescription Reminder'),
        ('health_tip', 'Health Tip'),
        ('promotional', 'Promotional'),
        ('appointment', 'Appointment'),
    ]
    
    phone_number = models.CharField(max_length=15)
    message = models.TextField()
    media_url = models.URLField(null=True, blank=True)
    message_type = models.CharField(max_length=50, choices=WHATSAPP_TYPES)
    
    related_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    related_order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, blank=True)
    
    whatsapp_message_id = models.CharField(max_length=100, blank=True)
    is_sent = models.BooleanField(default=False)
    sent_at = models.DateTimeField(null=True, blank=True)
    read_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"WhatsApp to {self.phone_number}"


class CoachingSession(models.Model):
    """Health coaching sessions"""
    
    SESSION_STATUS = [
        ('scheduled', 'Scheduled'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='coaching_sessions')
    coach = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='coached_sessions')
    
    topic = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=SESSION_STATUS, default='scheduled')
    
    scheduled_date = models.DateTimeField()
    duration_minutes = models.IntegerField(default=30)
    
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Coaching - {self.user.username} - {self.topic}"


class VoiceChat(models.Model):
    """Voice chat records with consultants"""
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='voice_chats')
    consultant = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='consultant_chats')
    
    topic = models.CharField(max_length=255, blank=True)
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(null=True, blank=True)
    duration_seconds = models.IntegerField(null=True, blank=True)
    
    call_recording_url = models.URLField(null=True, blank=True)
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"Voice Chat - {self.user.username}"
