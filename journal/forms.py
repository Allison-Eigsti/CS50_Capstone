from django import forms
from .models import Entry, Profile

class NewEntry(forms.ModelForm):
    body = forms.CharField(
        required=True,
        label = '',
        widget=forms.Textarea(attrs={
            'class': 'entry-textarea',
            'placeholder': 'Begin writing here...',
            'rows': 6
        })
    )
    class Meta:
        model = Entry
        fields = ['title', 'public', 'pinned', 'body']


class UpdateProfile(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image', 'bio']
        widgets = {
            'bio': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Share a little about yourself...'
            })
        }
