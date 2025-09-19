from django.urls import path
from.views import task_list, create_task, update_task, delete_task, comment_list, create_comment, update_comment, delete_comment

urlpatterns = [
    path("tasks/",  task_list, name="task_list"),
    path("create_task/",  create_task, name="create_task"),
    path("update_task/<int:pk>/",  update_task, name="update_task"),
    path("delete_task/<int:pk>/",  delete_task, name="delete_task"),

    path("comments/",  comment_list, name="comment_list"),
    path("create_comment/",  create_comment, name="create_comment"),
    path("update_comment/<int:pk>/",  update_comment, name="update_comment"),
    path("delete_comment/<int:pk>/",  delete_comment,  name="delete_comment")
]