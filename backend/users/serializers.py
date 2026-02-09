"""
Users app serializers
"""
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, VerificationToken
import bcrypt


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = [
            'id', 'user', 'age_group', 'phone', 'address', 'city', 'state',
            'pincode', 'latitude', 'longitude', 'profile_picture', 'date_of_birth',
            'medical_conditions', 'allergies', 'is_verified', 'created_at'
        ]


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)
    phone = serializers.CharField(max_length=15)
    age_group = serializers.ChoiceField(choices=UserProfile.AGE_CHOICES)
    
    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists")
        return value
    
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists")
        return value
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name']
        )
        
        profile = UserProfile.objects.create(
            user=user,
            phone=validated_data['phone'],
            age_group=validated_data['age_group']
        )
        
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class UpdateProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = [
            'age_group', 'phone', 'address', 'city', 'state', 'pincode',
            'latitude', 'longitude', 'profile_picture', 'date_of_birth',
            'medical_conditions', 'allergies'
        ]
