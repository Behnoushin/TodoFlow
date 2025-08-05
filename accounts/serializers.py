# -------------------   Django imports ------------------------
from django.utils import timezone
# -------------------  DRF imports   ------------------------
from rest_framework import serializers
# -------------------   Apps imports ------------------------
from .models import User, OTP
from utility.serializers import BaseSerializer
# -------------------   Other imports ------------------------
from datetime import timedelta

##################################################################################
#                             Register serializers                               #
##################################################################################

class RegisterSerializer(BaseSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ('email', 'username', 'password')
    
    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user
    
##################################################################################
#                         User Profile serializers                               #
##################################################################################

class UserProfileSerializer(BaseSerializer):
    class Meta:
        model = User
        fields = "__all__"
        read_only_fields = ('email',)

##################################################################################
#                           Change Password serializers                          #
##################################################################################

class ChangePasswordSerializer(BaseSerializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    class Meta:
        model = User
        fields = ('old_password', 'new_password')

##################################################################################
#                           OTP Verify serializers                               #
##################################################################################

class OTPVerifySerializer(BaseSerializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=6)
    
    class Meta:
        model = OTP
        fields = ['email', 'code']
        
    def validate(self, attrs):
        email = attrs.get('email')
        code = attrs.get('code')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("No user found with this email.")

        try:
            otp_obj = OTP.objects.filter(user=user, code=code, is_used=False).latest('created_at')
        except OTP.DoesNotExist:
            raise serializers.ValidationError("Invalid or already used OTP code.")

        if timezone.now() - otp_obj.created_at > timedelta(minutes=5):
            raise serializers.ValidationError("OTP code has expired.")

        otp_obj.is_used = True
        otp_obj.save()
        user.is_active = True
        user.save()

        return attrs
