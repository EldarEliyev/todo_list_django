from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_created_task_email(task_title):
    send_mail(
        subject="New Created the Task",
        message=f"New Added the Task: {task_title}",
        from_email="eldar6251@gmail.com",
        recipient_list=["liyev7773@gmail.com"],
        fail_silently=False,
    )