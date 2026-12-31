from django.db import models
from django.contrib.auth.models import User
from problems.models import Problem


class Solution(models.Model):

    STATUS_CHOICES = [
        ('proposed', 'Proposed'),
        ('testing', 'Being Tested'),
        ('successful', 'Successful'),
        ('unsuccessful', 'Unsuccessful'),
    ]

    problem = models.ForeignKey(
        Problem,
        on_delete=models.CASCADE,
        related_name='solutions'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    implementation_plan = models.TextField()

    expected_impact = models.TextField()

    results = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='proposed'
    )

    proposed_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title



class SolutionEvaluation(models.Model):

    EVALUATION_STATUS = [
        ('testing', 'Being Tested'),
        ('successful', 'Successful'),
        ('unsuccessful', 'Unsuccessful'),
    ]

    solution = models.ForeignKey(
        Solution,
        on_delete=models.CASCADE,
        related_name='evaluations'
    )

    evaluated_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='solution_evaluations'
    )

    status = models.CharField(
        max_length=20,
        choices=EVALUATION_STATUS,
        default='testing'
    )

    results = models.TextField(
        help_text='Describe what happened when you tested this solution.'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.solution.title} - {self.evaluated_by.username}"
