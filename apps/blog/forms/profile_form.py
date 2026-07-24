from django import forms
from apps.blog.models import UserProfile


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = (
            'bio',
            'avatar',
            'github_url',
            'telegram'
        )
        labels = {
            'bio': 'О себе',
            'avatar': 'Аватар',
            'github_url': 'GitHub',
            'telegram': 'Telegram',
        }
        widgets = {
            'bio': forms.Textarea(attrs={
                'placeholder': 'Расскажите коротко о себе',
                'rows': 5,
            }),
            'github_url': forms.URLInput(attrs={
                'placeholder': 'https://github.com/username',
            }),
            'telegram': forms.TextInput(attrs={
                'placeholder': '@username',
            }),
        }
