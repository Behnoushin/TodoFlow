# -----------------  Django imports   ------------------------
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
# -------------------  DRF imports   ------------------------
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
# -------------------   Apps imports ------------------------
from .models import User, OTP
from .serializers import (
    RegisterSerializer,
    UserProfileSerializer,
    ChangePasswordSerializer,
    OTPVerifySerializer,
)
from .utils import send_otp_email, generate_otp
from utility.views import BaseAPIView

##################################################################################
#                             Register Views                                     #
##################################################################################

class RegisterView(BaseAPIView, generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

    def perform_create(self, serializer):
        user = serializer.save(is_active=False)
        code = generate_otp()
        OTP.objects.create(user=user, code=code)
        send_otp_email(user, code)

##################################################################################
#                          User Profile Views                                    #
##################################################################################

class UserProfileView(BaseAPIView, generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

##################################################################################
#                           Change Password Views                                #
##################################################################################

class ChangePasswordView(BaseAPIView, generics.UpdateAPIView):
    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

    def update(self, request, *args, **kwargs):
        user = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        old_password = serializer.data.get('old_password')
        new_password = serializer.data.get('new_password')

        if not user.check_password(old_password):
            return Response({"old_password": ["Wrong password."]}, status=status.HTTP_400_BAD_REQUEST)

        try:
            validate_password(new_password, user)
        except ValidationError as e:
            return Response({"new_password": e.messages}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(new_password)
        user.save()
        return Response({"detail": "Password updated successfully."}, status=status.HTTP_200_OK)

##################################################################################
#                             OTP Verify Views                                   #
##################################################################################

class OTPVerifyView(BaseAPIView, generics.GenericAPIView):
    serializer_class = OTPVerifySerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            return Response({"message": "Account successfully activated!"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
