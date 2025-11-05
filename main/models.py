from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    class StatusChoices(models.TextChoices):
        NOT_STARTED = 'Yangi','1'
        IN_PROGRESS = 'Jarayonda','2'
        COMPLETED = 'Bajarildi','3'

    title = models.CharField(max_length=255)
    details = models.TextField(blank=True, null=True)
    deadline = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=StatusChoices.choices, default=StatusChoices.NOT_STARTED)
    created_at = models.DateTimeField(auto_now_add=True)

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title