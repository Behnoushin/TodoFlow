from celery import shared_task
from django.utils import timezone
from django.core.mail import send_mail
from .models import Task

@shared_task
def send_deadline_reminder():
    now = timezone.now()
    reminder_time = now + timezone.timedelta(minutes=10)
    tasks_to_remind = Task.objects.filter(
        deadline__lte=reminder_time,
        deadline__gte=now,
        is_done=False,
        is_archived=False,
        is_deleted=False
    )
    for task in tasks_to_remind:
        subject = f"Reminder: Task '{task.title}' Deadline Approaching"
        message = f"Dear {task.user.username},\n\nYour task '{task.title}' is due at {task.deadline}.\nPlease make sure to complete it on time."
        recipient = task.user.email
        if recipient:
            send_mail(subject, message, 'noreply@todoflow.com', [recipient])
