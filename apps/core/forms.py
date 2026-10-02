from django import forms

from apps.accounts.models import WaitlistEntry, ContactMessage


class WaitlistForm(forms.ModelForm):
    class Meta:
        model = WaitlistEntry
        fields = ['email', 'version_interest']
        widgets = {
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com'}),
            'version_interest': forms.Select(choices=[
                ('v3', 'v3 - GeoIP, dynamic learning'),
                ('saas', 'SaaS platform'),
                ('both', 'Both'),
            ]),
        }


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com'}),
            'subject': forms.TextInput(attrs={'placeholder': 'What\'s this about?'}),
            'message': forms.Textarea(attrs={'placeholder': 'Your message', 'rows': 5}),
        }
