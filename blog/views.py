from django.shortcuts import render, redirect, get_object_or_404
from .models import BlogPost
from .forms import BlogPostForm

def index(request):
    blogs = BlogPost.objects.all().order_by('-created_date')
    return render(request, 'blog/index.html', {'blogs': blogs})

def add_blog(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = BlogPostForm()
    return render(request, 'blog/add_edit.html', {'form': form})

def view_blog(request, pk):
    blog = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'blog/detail.html', {'blog': blog})

def edit_blog(request, pk):
    blog = get_object_or_404(BlogPost, pk=pk)
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = BlogPostForm(instance=blog)
    return render(request, 'blog/add_edit.html', {'form': form})

def delete_blog(request, pk):
    blog = get_object_or_404(BlogPost, pk=pk)
    blog.delete()
    return redirect('index')
