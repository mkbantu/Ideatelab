from django.db import models
from django.contrib.auth.models import User


class Problem(models.Model):

    CATEGORY_CHOICES = [
        ('education', 'Education'),
        ('technology', 'Technology'),
        ('environment', 'Environment'),
        ('health', 'Health'),
        ('transport', 'Transport'),
        ('community', 'Community'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField()

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    location = models.CharField(
        max_length=200,
        blank=True
    )

    reported_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class ProblemImage(models.Model):

    problem = models.ForeignKey(
        Problem,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='problem_images/'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.problem.title}"