# -------------------   Django imports ------------------------
from django.db import models
# -------------------   Apps imports ------------------------
from utility.models import BaseModel
from accounts.models import User
from .choices import PriorityStatusChoices, TaskStatus

##################################################################################
#                             Category Model                                     #
##################################################################################

class Category(BaseModel):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')

    def __str__(self):
        return self.name

##################################################################################
#                                Tag Model                                       #
##################################################################################

class Tag(BaseModel):
    name = models.CharField(max_length=50)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tags")

    def __str__(self):
        return self.name

##################################################################################
#                                Task Model                                      #
##################################################################################

class Task(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    shared_with = models.ManyToManyField(User, related_name='shared_tasks', blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')
    tags = models.ManyToManyField(Tag, blank=True, related_name='tasks')
    attachment = models.FileField(upload_to='attachments/', null=True, blank=True)
    priority = models.CharField(max_length=10, choices=PriorityStatusChoices.choices, default=PriorityStatusChoices.MEDIUM)
    status = models.CharField(max_length=20,choices=TaskStatus.choices,default=TaskStatus.PENDING)
    deadline = models.DateTimeField(null=True, blank=True)
    start_date = models.DateTimeField(null=True, blank=True)
    end_date = models.DateTimeField(null=True, blank=True)
    is_done = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False, help_text="Is this task archived?")

    def __str__(self):
        return self.title
    
##################################################################################
#                             Comment Model                                      #
##################################################################################

class Comment(BaseModel):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
        
    def __str__(self):
        return f'Comment {self.user.username} for {self.task.title}'