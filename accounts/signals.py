from django.dispatch import receiver
from django.db.models.signals import post_save
from django.core.mail import send_mail
from .models import User

@receiver(post_save, sender=User)
def welcome_new_user(sender, instance, created, **kwargs):
    if created:
        subject = "Welcome to TodoFlow!"
        message = f"Hi {instance.username},\n\nWelcome to TodoFlow! We're happy to have you here."
        from_email = 'noreply@todoflow.com'
        recipient_list = [instance.email]

        try:
            send_mail(subject, message, from_email, recipient_list)
        except Exception as e:
            print(f"Email sending failed: {e}")
