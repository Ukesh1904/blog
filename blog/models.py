from encodings.punycode import T
from pyexpat import model
from turtle import ondrag

from django.db import models
from django_ckeditor_5.fields import CKEditor5Field

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=100,null = True)
    content = CKEditor5Field('Text', config_name='extends', null  = True)
    category = models.ForeignKey('Category', on_delete=models.CASCADE, null= True)
    author = models.ForeignKey('Author', on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    tag = models.ManyToManyField('Tag', null = True)

    def __str__(self):
        return self.title

class Author(models.Model):
    name = models.CharField(max_length=200)
    email = models.TextField()

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=200)
    description = CKEditor5Field('Text', config_name='extends')

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name
