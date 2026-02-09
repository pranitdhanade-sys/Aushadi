"""
Core utilities for datetime, cookies, and session management
"""

from datetime import datetime, timedelta, timezone
import json
import hashlib
from django.http import HttpResponse
from django.utils import timezone as django_tz


class SessionManager:
    """Manage user sessions with timeout"""
    
    SESSION_TIMEOUT_SECONDS = 1800  # 30 minutes
    
    @staticmethod
    def create_session(user_id):
        """Create a new session"""
        session_id = hashlib.sha256(
            f"{user_id}{datetime.now().timestamp()}".encode()
        ).hexdigest()
        
        created_at = datetime.now(timezone.utc)
        expires_at = created_at + timedelta(seconds=SessionManager.SESSION_TIMEOUT_SECONDS)
        
        return {
            'session_id': session_id,
            'user_id': user_id,
            'created_at': created_at.isoformat(),
            'expires_at': expires_at.isoformat(),
            'is_active': True
        }
    
    @staticmethod
    def validate_session(session_data):
        """Validate if session is still active"""
        expires_at = datetime.fromisoformat(session_data['expires_at'])
        current_time = datetime.now(timezone.utc)
        
        return current_time < expires_at
    
    @staticmethod
    def extend_session(session_data):
        """Extend session timeout"""
        session_data['expires_at'] = (
            datetime.now(timezone.utc) + 
            timedelta(seconds=SessionManager.SESSION_TIMEOUT_SECONDS)
        ).isoformat()
        return session_data


class CookieManager:
    """Manage HTTP cookies"""
    
    @staticmethod
    def set_cookie(response, key, value, max_age=None, secure=False, http_only=True):
        """Set HTTP cookie"""
        response.set_cookie(
            key=key,
            value=value,
            max_age=max_age,
            secure=secure,
            httponly=http_only,
            samesite='Lax'
        )
        return response
    
    @staticmethod
    def get_cookie(request, key, default=None):
        """Get cookie value"""
        return request.COOKIES.get(key, default)
    
    @staticmethod
    def delete_cookie(response, key):
        """Delete cookie"""
        response.delete_cookie(key)
        return response


class DateTimeUtilities:
    """DateTime utilities for various operations"""
    
    @staticmethod
    def get_current_datetime():
        """Get current datetime in UTC"""
        return datetime.now(timezone.utc)
    
    @staticmethod
    def calculate_delivery_date(order_date, days=3):
        """Calculate estimated delivery date"""
        return order_date + timedelta(days=days)
    
    @staticmethod
    def calculate_refund_eligibility(order_date, refund_window_days=30):
        """Check if order is eligible for refund"""
        days_since_order = (DateTimeUtilities.get_current_datetime() - order_date).days
        return days_since_order <= refund_window_days
    
    @staticmethod
    def is_medicine_expired(expiry_date):
        """Check if medicine is expired"""
        today = datetime.now().date()
        return expiry_date <= today
    
    @staticmethod
    def format_datetime(dt, format_string='%Y-%m-%d %H:%M:%S'):
        """Format datetime to string"""
        if isinstance(dt, str):
            dt = datetime.fromisoformat(dt)
        return dt.strftime(format_string)
    
    @staticmethod
    def get_time_difference(start_time, end_time):
        """Calculate difference between two times"""
        if isinstance(start_time, str):
            start_time = datetime.fromisoformat(start_time)
        if isinstance(end_time, str):
            end_time = datetime.fromisoformat(end_time)
        
        diff = end_time - start_time
        return {
            'days': diff.days,
            'hours': diff.seconds // 3600,
            'minutes': (diff.seconds % 3600) // 60,
            'total_seconds': diff.total_seconds()
        }
    
    @staticmethod
    def get_coaching_session_duration(session_id, start_time, end_time):
        """Calculate coaching session duration"""
        return DateTimeUtilities.get_time_difference(start_time, end_time)


# Export utilities
session_manager = SessionManager()
cookie_manager = CookieManager()
datetime_utils = DateTimeUtilities()
