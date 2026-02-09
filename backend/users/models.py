"""
Users app models - User profiles and authentication
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from datetime import datetime
import bcrypt


class UserProfile(models.Model):
    """Extended user profile with additional information"""
    
    AGE_CHOICES = [
        ('child', 'Child (0-5)'),
        ('young_child', 'Young Child (6-12)'),
        ('teen', 'Teen (13-17)'),
        ('adult', 'Adult (18-65)'),
        ('senior', 'Senior (65+)'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    age_group = models.CharField(max_length=20, choices=AGE_CHOICES, default='adult')
    phone = models.CharField(
        max_length=15,
        validators=[RegexValidator(regex=r'^\d{10,15}$')],
        unique=True
    )
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    medical_conditions = models.TextField(help_text="Comma-separated medical conditions")
    allergies = models.TextField(help_text="Comma-separated allergies")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_verified = models.BooleanField(default=False)
    session_timeout = models.IntegerField(default=1800, help_text="Session timeout in seconds")
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username}'s Profile"


class VerificationToken(models.Model):
    """Email verification tokens"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    token = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    
    def is_valid(self):
        return datetime.now() < self.expires_at
    
    def __str__(self):
        return f"Token for {self.user.username}"


class LoginHistory(models.Model):
    """Track user login history"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='login_history')
    ip_address = models.GenericIPAddressField()
    device_info = models.CharField(max_length=255)
    login_time = models.DateTimeField(auto_now_add=True)
    logout_time = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.login_time}"
