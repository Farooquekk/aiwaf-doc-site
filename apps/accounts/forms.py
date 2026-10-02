from django import forms

from .models import Profile


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'company', 'avatar_url']
        widgets = {
            'bio': forms.Textarea(attrs={'placeholder': 'A short bio', 'rows': 3}),
            'company': forms.TextInput(attrs={'placeholder': 'Where you work (optional)'}),
            'avatar_url': forms.URLInput(attrs={'placeholder': 'https://...'}),
        }
