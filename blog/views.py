from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import Post

class IndexView(View):
    def get(self, request):
        posts = Post.objects.all()
        return render(request, 'index.html', {'posts': posts})


class DetailPostView(View):
    def get(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        return render(request, 'detail_post.html', {'post': post})


class CreatePostView(View):
    def get(self, request):
        return render(request, 'create_post.html')

    def post(self, request):
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')

        Post.objects.create (
            title=title, 
            content=content, 
            image=image
        )
        return redirect('blog:index')


class EditPostView(View):
    def get(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        return render(request, 'edit_post.html', {'post': post})

    def post(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')

        if request.FILES.get('image'):
            post.image = request.FILES.get('image')

        post.save()
        return redirect('blog:index')



class DeletePostView(View):
    def get(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        return render(request, 'delete_post.html', {'post': post})

    def post(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        post.delete()
        return redirect('blog:index')
