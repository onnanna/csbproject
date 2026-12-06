from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    task_text = models.TextField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
