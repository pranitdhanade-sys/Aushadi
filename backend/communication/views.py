"""
Communication app views - Email, SMS, WhatsApp integration
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone
from twilio.rest import Client
import requests
from datetime import datetime
from .models import (
    Email, SMS, WhatsAppMessage, NotificationPreference,
    CoachingSession, VoiceChat
)
from .serializers import (
    SendEmailSerializer, SendSMSSerializer, SendWhatsAppSerializer,
    NotificationPreferenceSerializer, CoachingSessionSerializer
)


# Initialize Twilio client
twilio_client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)


class SendEmailView(APIView):
    """Send email notifications"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = SendEmailSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            email_obj = Email.objects.create(
                recipient=serializer.validated_data['recipient'],
                subject=serializer.validated_data['subject'],
                body=serializer.validated_data['body'],
                email_type=serializer.validated_data['email_type'],
                related_user=request.user if request.user.is_authenticated else None
            )
            
            # Send email
            send_mail(
                email_obj.subject,
                email_obj.body,
                settings.EMAIL_HOST_USER,
                [email_obj.recipient],
                fail_silently=False,
            )
            
            email_obj.is_sent = True
            email_obj.sent_at = timezone.now()
            email_obj.save()
            
            return Response({
                'message': 'Email sent successfully',
                'id': email_obj.id
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class SendSMSView(APIView):
    """Send SMS via Twilio"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = SendSMSSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            sms_obj = SMS.objects.create(
                phone_number=serializer.validated_data['phone_number'],
                message=serializer.validated_data['message'],
                sms_type=serializer.validated_data['sms_type'],
                related_user=request.user if request.user.is_authenticated else None
            )
            
            # Send SMS via Twilio
            message = twilio_client.messages.create(
                body=sms_obj.message,
                from_=settings.TWILIO_PHONE_NUMBER,
                to=sms_obj.phone_number
            )
            
            sms_obj.twilio_sid = message.sid
            sms_obj.is_sent = True
            sms_obj.sent_at = timezone.now()
            sms_obj.save()
            
            return Response({
                'message': 'SMS sent successfully',
                'id': sms_obj.id,
                'sid': message.sid
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class SendWhatsAppView(APIView):
    """Send WhatsApp messages"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = SendWhatsAppSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            whatsapp_obj = WhatsAppMessage.objects.create(
                phone_number=serializer.validated_data['phone_number'],
                message=serializer.validated_data['message'],
                media_url=serializer.validated_data.get('media_url'),
                message_type=serializer.validated_data['message_type'],
                related_user=request.user if request.user.is_authenticated else None
            )
            
            # Send WhatsApp message via Twilio
            message = twilio_client.messages.create(
                body=whatsapp_obj.message,
                from_='whatsapp:' + settings.TWILIO_PHONE_NUMBER,
                to='whatsapp:' + whatsapp_obj.phone_number
            )
            
            whatsapp_obj.whatsapp_message_id = message.sid
            whatsapp_obj.is_sent = True
            whatsapp_obj.sent_at = timezone.now()
            whatsapp_obj.save()
            
            return Response({
                'message': 'WhatsApp message sent successfully',
                'id': whatsapp_obj.id,
                'message_id': message.sid
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class NotificationPreferenceView(APIView):
    """Manage user notification preferences"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        preference, _ = NotificationPreference.objects.get_or_create(user=request.user)
        serializer = NotificationPreferenceSerializer(preference)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request):
        preference, _ = NotificationPreference.objects.get_or_create(user=request.user)
        serializer = NotificationPreferenceSerializer(
            preference, data=request.data, partial=True
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CoachingSessionView(APIView):
    """Schedule and manage coaching sessions"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        sessions = CoachingSession.objects.filter(user=request.user)
        serializer = CoachingSessionSerializer(sessions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = CoachingSessionSerializer(data=request.data)
        
        if serializer.is_valid():
            session = serializer.save(user=request.user)
            
            # Send notification to user
            send_mail(
                'Coaching Session Scheduled',
                f'Your coaching session on {session.topic} has been scheduled for {session.scheduled_date}',
                settings.EMAIL_HOST_USER,
                [request.user.email],
            )
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VoiceChatView(APIView):
    """Initialize voice chat sessions"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        voice_chats = VoiceChat.objects.filter(user=request.user)
        
        return Response({
            'total_calls': voice_chats.count(),
            'active_calls': voice_chats.filter(ended_at__isnull=True).count()
        }, status=status.HTTP_200_OK)
    
    def post(self, request):
        topic = request.data.get('topic', '')
        
        try:
            voice_chat = VoiceChat.objects.create(
                user=request.user,
                topic=topic
            )
            
            return Response({
                'id': voice_chat.id,
                'message': 'Voice chat initiated',
                'started_at': voice_chat.started_at
            }, status=status.HTTP_201_CREATED)
        
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
