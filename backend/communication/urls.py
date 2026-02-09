"""
Communication app URLs
"""
from django.urls import path
from .views import (
    SendEmailView, SendSMSView, SendWhatsAppView,
    NotificationPreferenceView, CoachingSessionView,
    VoiceChatView
)

app_name = 'communication'

urlpatterns = [
    path('email/send/', SendEmailView.as_view(), name='send_email'),
    path('sms/send/', SendSMSView.as_view(), name='send_sms'),
    path('whatsapp/send/', SendWhatsAppView.as_view(), name='send_whatsapp'),
    path('preferences/', NotificationPreferenceView.as_view(), name='notification_preferences'),
    path('coaching/', CoachingSessionView.as_view(), name='coaching_session'),
    path('voice-chat/', VoiceChatView.as_view(), name='voice_chat'),
]
