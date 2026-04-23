from django import forms
from .models import SkillRequest

class SkillRequestForm(forms.ModelForm):
    class Meta:
        model = SkillRequest
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3,
                'placeholder': 'Introduce yourself and explain what you want to learn...'
            })
        }
