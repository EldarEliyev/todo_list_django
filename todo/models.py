from django.db import models
from django.utils import timezone 

class Task(models.Model):
    
    TASK_STATUS = [
        ("processing",  "Processing"),
        ("completed",  "Completed"),
        ("pending",  "Pending"),
        ("canceled",  "Canceled")
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    is_active = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=TASK_STATUS, default="cancelled",  null=True, blank=True)
    deadline = models.DateTimeField(default=timezone.now)
    is_completed = models.BooleanField(default=False)
    is_selected = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.task)

class Like(models.Model):
    task = models.ForeignKey(Task, related_name="task_likes", on_delete=models.CASCADE, null=True, blank=True)
    comment = models.ForeignKey(Comment, related_name="comment_likes", on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return str(self.task)
    
