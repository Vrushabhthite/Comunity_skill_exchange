from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'profile_image', 'skills_offered', 'skills_wanted',
                  'experience_level', 'availability', 'location']
        widgets = {
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'skills_offered': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Python, Guitar, Photography'}),
            'skills_wanted': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Cooking, Spanish, Drawing'}),
            'experience_level': forms.Select(attrs={'class': 'form-select'}),
            'availability': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Weekends, Evenings'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City, Country'}),
        }
