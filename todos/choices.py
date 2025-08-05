from django.db.models import TextChoices

class PriorityStatusChoices(TextChoices):
    LOW = 'low', 'Low',
    MEDIUM = 'medium', 'Medium',
    HIGHT = 'high', 'High'
    
class TaskStatus(TextChoices):
    PENDING = 'pending', 'Pending'
    IN_PROGRESS = 'in_progress', 'In Progress'
    COMPLETED = 'done', 'Completed'