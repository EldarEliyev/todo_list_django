from rest_framework import serializers
from .models import Task, Comment

class CommentSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = [ "id",  "comment", "task", "like_count"]  # task əlavə olundu

    def get_like_count(self, obj):
        return obj.comment_likes.count()

class TaskSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = ["id", "title", "description", "like_count", "is_active", "is_completed", "comments"]

    def get_like_count(self, obj):
        return obj.task_likes.count()
