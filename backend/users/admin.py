from django.contrib import admin
from .models import UserProfile, VerificationToken, LoginHistory

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'age_group', 'phone', 'is_verified', 'created_at']
    search_fields = ['user__username', 'phone', 'city']

@admin.register(VerificationToken)
class VerificationTokenAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at', 'expires_at']

@admin.register(LoginHistory)
class LoginHistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'ip_address', 'login_time', 'logout_time']
