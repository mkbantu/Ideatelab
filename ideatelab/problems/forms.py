from django import forms
from .models import Problem


class ProblemForm(forms.ModelForm):

    class Meta:
        model = Problem

        fields = [
            'title',
            'description',
            'category',
            'location',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter the problem title',
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Describe the problem in detail...',
                'rows': 5,
            }),

            'location': forms.TextInput(attrs={
                'placeholder': 'Where is this problem happening?',
            }),
        }