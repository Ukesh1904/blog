from django import forms

import blog
from .models import Blog

class BlogCreationForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['title', 'content', 'category', 'author', 'tag']

class BlogEditForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['title', 'content', 'category', 'author', 'tag']
