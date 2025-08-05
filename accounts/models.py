# -----------------  Django imports   ------------------------
from django.db import models
from django.utils import timezone
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
# -------------------   Apps imports ------------------------
from utility.models import BaseModel
# -------------------   Other imports ------------------------
from datetime import timedelta

##################################################################################
#                                 User Model                                     #
##################################################################################

class User(AbstractUser):
    email = models.EmailField(unique=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

##################################################################################
#                                 OTP Model                                      #
##################################################################################

class OTP(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)

    def is_valid(self):
        return timezone.now() <= self.created_at + timedelta(minutes=5)

    def __str__(self):
        return f"OTP for {self.user.email}"    