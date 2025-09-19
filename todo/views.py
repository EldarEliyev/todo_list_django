from django.shortcuts import render, redirect, get_object_or_404
from.models import Task, Comment, Like 
from.serializers import CommentSerializer, TaskSerializer
from.forms import TaskForm, CommentForm
from.tasks import send_created_task_email
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    @action(detail=True,  methods=['post'])
    def toggle_task_like(self, request, pk=None):
        task = self.get_object()
        like = Like.objects.filter(task=task).first()

        if like:
            like.delete()
            message = "Unliked task"
        else:
            Like.objects.create(task=task, comment=None)
            message = "Liked Successfully Task"
        return Response({"message": message,  "like_count": task.task_likes.count()})

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    @action(detail=True, methods=['post'])
    def toggle_comment_like(self, request, pk=None):
        comment = self.get_object()
        like =  Like.objects.filter(comment=comment).first()

        if like:
            like.delete()
            message = "Unliked Comment"
        else:
            Like.objects.create(task=None, comment=comment)
            message = "Liked Successfully Comment"
        return Response({"message": message,  "like_count": comment.comment_likes.count()})
    
#Task CRUD:

def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request,  "task_list.html",  {"tasks": tasks})

def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            send_created_task_email.delay(task.title)
            return redirect("task_list")
    else:
        form = TaskForm()
    return render(request,  "create_task.html",  {"form": form})

def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)
    return render(request,  "update_task.html",  {"form": form})

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("task_list")
    return render(request,  "delete_task.html")

#Comment CRUD:

def comment_list(request):
    comments = Comment.objects.all().order_by('-created_at')
    return render(request,  "comment_list.html",  {"comments": comments})

def create_comment(request):
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm()
    return render(request,  "create_comment.html",  {"form": form})

def update_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm(instance=comment)
    return render(request,  "update_comment.html",  {"form": form})

def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        comment.delete()
        return redirect("comment_list")
    return render(request,  "delete_comment.html",  {"comment": comment})