from django import forms
from .models import Investigation


class InvestigationForm(forms.ModelForm):

    class Meta:
        model = Investigation

        fields = [
            'title',
            'description',
            'possible_cause',
            'findings',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Give your investigation a title',
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Describe what you want to investigate...',
                'rows': 5,
            }),

            'possible_cause': forms.Textarea(attrs={
                'placeholder': 'What do you think might be causing this problem?',
                'rows': 4,
            }),

            'findings': forms.Textarea(attrs={
                'placeholder': 'Record your investigation findings...',
                'rows': 5,
            }),
        }