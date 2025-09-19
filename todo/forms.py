from django import forms 
from.models import Task, Comment 

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task 
        fields = ["title",  "description",  "is_active",  "deadline",  "is_active",  "is_completed",  "status"]

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment 
        fields = ["comment",  "task"]

        