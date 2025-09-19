from django.urls import path, include
from.views import TaskViewSet, CommentViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register(r'tasks',  TaskViewSet)
router.register(r'comments',  CommentViewSet)

urlpatterns = [
    path("api/",  include(router.urls))
]