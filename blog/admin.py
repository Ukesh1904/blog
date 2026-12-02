from django.contrib import admin
from .models import Blog, Author, Category, Tag

# Register your models here.
# @admin.register(Blog)
# class DepartmentAdmin(admin.ModelAdmin):
#     list_display = ('title', 'content', 'category', 'author', 'created_at')
#     search_fields = ('title', )
#     ordering = ('title', )

admin.site.register(Blog)
admin.site.register(Author)
admin.site.register(Category)
admin.site.register(Tag)
