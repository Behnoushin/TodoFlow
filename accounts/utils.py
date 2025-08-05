import random
from django.core.mail import send_mail

def generate_otp():
    return str(random.randint(100000, 999999))

def send_otp_email(user, code):
    subject = 'Your account activation code'
    message = f'Hello dear {user.username} \n Your activation code: {code}'
    from_email = 'noreply@todoflow.com'
    send_mail(subject, message, from_email, [user.email])
