from django.db import models
from django.contrib.auth.models import User
from problems.models import Problem


class Investigation(models.Model):

    problem = models.ForeignKey(
        Problem,
        on_delete=models.CASCADE,
        related_name='investigations'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    possible_cause = models.TextField()

    findings = models.TextField(blank=True)

    investigated_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title