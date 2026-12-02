from django.shortcuts import render, redirect
from django.http import HttpResponse
import blog
from .models import Blog, Category, Author, Tag
from rest_framework import  viewsets
from .serializers import BlogSerializer, CategorySerializer, AuthorSerializer, TagSerializer
from .forms import BlogCreationForm, BlogEditForm

# Create your views here.
class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

# Create new Doctor form
def create_blog(request):
    form = BlogCreationForm()
    if request.method == "POST":
        form = BlogCreationForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')

    context = {
        'form': form
    }
    return render(request, 'home/blogcreate.html', context)


# Edit existing doctor
def edit_blog(request, blog_id):
    doctor = Blog.objects.get(id = blog_id)
    form = BlogEditForm(instance=blog)
    if request.method == "POST":
        form = BlogEditForm(
            data=request.POST,
            files=request.FILES,
            instance=blog,
        )
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {
        'blog': blog,
        'form': form,
    }
    return render(request, 'home/blogedit.html', context)

def delete_blog(request, blog_id):
    try:
        doctor = Blog.objects.get(id=blog_id)
    except Blog.DoesNotExist:
        return HttpResponse("Blog not found.", status=404)
    doctor.delete()
    return redirect('home')
