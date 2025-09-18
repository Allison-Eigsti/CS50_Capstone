from django import forms
from .models import Entry

class NewEntry(forms.ModelForm):
    body = forms.CharField(
        required=True,
        label = '',
        widget=forms.Textarea(attrs={
            'class': 'entry-textarea',
            'placeholder': 'Begin writing here...'
        })
    )
    class Meta:
        model = Entry
        fields = ['title', 'body','public', 'pinned']
