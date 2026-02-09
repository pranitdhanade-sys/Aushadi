"""
Communication app serializers
"""
from rest_framework import serializers
from .models import (
    NotificationPreference, Email, SMS, WhatsAppMessage,
    CoachingSession, VoiceChat
)


class NotificationPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = NotificationPreference
        fields = [
            'email_notifications', 'sms_notifications', 'whatsapp_notifications',
            'order_updates', 'promotional', 'health_tips', 'inventory_alerts'
        ]


class EmailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Email
        fields = ['id', 'recipient', 'subject', 'email_type', 'is_sent', 'sent_at']


class SMSSerializer(serializers.ModelSerializer):
    class Meta:
        model = SMS
        fields = ['id', 'phone_number', 'message', 'sms_type', 'is_sent', 'sent_at']


class WhatsAppMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = WhatsAppMessage
        fields = ['id', 'phone_number', 'message', 'message_type', 'is_sent', 'sent_at']


class CoachingSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoachingSession
        fields = [
            'id', 'topic', 'description', 'status', 'scheduled_date',
            'duration_minutes', 'notes', 'created_at'
        ]


class VoiceChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = VoiceChat
        fields = ['id', 'topic', 'started_at', 'ended_at', 'duration_seconds', 'notes']


class SendEmailSerializer(serializers.Serializer):
    recipient = serializers.EmailField()
    subject = serializers.CharField(max_length=255)
    body = serializers.CharField()
    email_type = serializers.CharField()


class SendSMSSerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=15)
    message = serializers.CharField(max_length=160)
    sms_type = serializers.CharField()


class SendWhatsAppSerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=15)
    message = serializers.CharField()
    media_url = serializers.URLField(required=False)
    message_type = serializers.CharField()
