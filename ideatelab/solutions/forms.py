from django import forms
from .models import Solution


class SolutionForm(forms.ModelForm):

    class Meta:
        model = Solution

        fields = [
            'title',
            'description',
            'implementation_plan',
            'expected_impact',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Give your solution a title',
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Explain your proposed solution...',
                'rows': 5,
            }),

            'implementation_plan': forms.Textarea(attrs={
                'placeholder': 'How will this solution be implemented?',
                'rows': 5,
            }),

            'expected_impact': forms.Textarea(attrs={
                'placeholder': 'What positive impact do you expect?',
                'rows': 4,
            }),
        }