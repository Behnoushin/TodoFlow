import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'TodoFlow.settings')

app = Celery('TodoFlow')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'send-deadline-reminders-every-5-minutes': {
        'task': 'todos.tasks.send_deadline_reminder',
        'schedule': crontab(minute='*/5'),
    },
}
