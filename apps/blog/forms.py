from django import forms

from .models import BlogPost, Tag


class BlogPostForm(forms.ModelForm):
    publish = forms.BooleanField(
        required=False,
        label='Submit for review (uncheck to save as a draft)',
        widget=forms.CheckboxInput(),
    )

    class Meta:
        model = BlogPost
        fields = ['title', 'excerpt', 'content', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Post title'}),
            'excerpt': forms.TextInput(attrs={'placeholder': 'One-line summary shown on the blog list (optional)'}),
            'content': forms.Textarea(attrs={'rows': 16, 'placeholder': 'Write in Markdown...'}),
            'tags': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['tags'].queryset = Tag.objects.all()
        self.fields['tags'].required = False
        self.fields['excerpt'].required = False
        if user is not None and user.is_staff:
            self.fields['publish'].label = 'Publish now (uncheck to save as a draft)'
        if self.instance.pk:
            self.fields['publish'].initial = self.instance.status in (BlogPost.PENDING, BlogPost.PUBLISHED)
