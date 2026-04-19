from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'field-input', 'placeholder': 'Тaqyrыp'}),
            'content': forms.Textarea(attrs={'class': 'field-input', 'rows': 6}),
        }
