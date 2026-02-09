from django.contrib import admin
from .models import (
    NotificationPreference, Email, SMS, WhatsAppMessage,
    CoachingSession, VoiceChat
)

@admin.register(NotificationPreference)
class NotificationPreferenceAdmin(admin.ModelAdmin):
    list_display = ['user', 'email_notifications', 'sms_notifications', 'whatsapp_notifications']

@admin.register(Email)
class EmailAdmin(admin.ModelAdmin):
    list_display = ['recipient', 'subject', 'email_type', 'is_sent', 'created_at']
    list_filter = ['email_type', 'is_sent', 'created_at']

@admin.register(SMS)
class SMSAdmin(admin.ModelAdmin):
    list_display = ['phone_number', 'sms_type', 'is_sent', 'created_at']
    list_filter = ['sms_type', 'is_sent']

@admin.register(WhatsAppMessage)
class WhatsAppMessageAdmin(admin.ModelAdmin):
    list_display = ['phone_number', 'message_type', 'is_sent', 'created_at']
    list_filter = ['message_type', 'is_sent']

@admin.register(CoachingSession)
class CoachingSessionAdmin(admin.ModelAdmin):
    list_display = ['user', 'topic', 'status', 'scheduled_date']
    list_filter = ['status', 'scheduled_date']

@admin.register(VoiceChat)
class VoiceChatAdmin(admin.ModelAdmin):
    list_display = ['user', 'consultant', 'started_at', 'ended_at', 'duration_seconds']
    list_filter = ['started_at']
