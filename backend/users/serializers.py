from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import UserProfile, Feedback


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['phone', 'role', 'avatar', 'child_name', 'child_age', 'is_vip', 'vip_expires_at']


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    phone = serializers.CharField(write_only=True, required=False, default='')
    child_name = serializers.CharField(write_only=True, required=False, default='')
    child_age = serializers.IntegerField(write_only=True, required=False, default=None)

    class Meta:
        model = User
        fields = ['username', 'password', 'email', 'phone', 'child_name', 'child_age']

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('该用户名已被注册')
        return value

    def validate_email(self, value):
        if value and User.objects.filter(email=value).exists():
            raise serializers.ValidationError('该邮箱已被注册')
        return value

    def create(self, validated_data):
        phone = validated_data.pop('phone', '')
        child_name = validated_data.pop('child_name', '')
        child_age = validated_data.pop('child_age', None)
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
        )
        UserProfile.objects.create(user=user, phone=phone, child_name=child_name, child_age=child_age)
        return user


class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'profile']


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')
        if not User.objects.filter(username=username).exists():
            raise serializers.ValidationError({'username': '该用户不存在，请先注册'})
        user = authenticate(username=username, password=password)
        if user is None:
            raise serializers.ValidationError({'password': '密码错误，请重新输入'})
        if not user.is_active:
            raise serializers.ValidationError('该账号已被禁用')
        return user

class UserProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['phone', 'child_name', 'child_age']

class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = ['id', 'name', 'phone', 'feedback_type', 'content', 'created_at']
        read_only_fields = ['id', 'created_at']
