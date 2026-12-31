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


class SolutionEvaluationForm(forms.ModelForm):

    class Meta:
        model = Solution
        fields = ['status', 'results']

        widgets = {
            'status': forms.Select(),
            'results': forms.Textarea(attrs={
                'placeholder': 'Describe what happened when this solution was tested. What worked? What did not work?',
                'rows': 6,
            }),
        }


from .models import Solution, SolutionEvaluation


class CommunityEvaluationForm(forms.ModelForm):

    class Meta:
        model = SolutionEvaluation
        fields = ['status', 'results']

        widgets = {
            'status': forms.Select(),

            'results': forms.Textarea(attrs={
                'placeholder': 'Describe what happened when you tested this solution. What worked? What did not work?',
                'rows': 6,
            }),
        }