from django.shortcuts import render
from django.views.generic import TemplateView, UpdateView, ListView, DetailView, CreateView, DeleteView
from .models import Post
from .forms import PostForm

class HomePageView(TemplateView):
    template_name = 'app/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['posts'] = Post.objects.all()
        return context

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

class BlogListView(ListView):
    model = Post
    template_name = 'app/blog_list.html'
    context_object_name = 'posts'
  

class PostListView(ListView):
    model = Post
    template_name = 'app/post_list.html'
    context_object_name = 'posts'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['posts'] = Post.objects.all()
        return context

class PostDetailView(DetailView):
    model = Post
    template_name = 'app/post_detail.html'
    context_object_name = 'post'


class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'app/post_create.html'
    success_url = '/'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdateView(UpdateView):
    model = Post
    template_name = 'app/post_update.html'
    fields = ['title', 'content']
    success_url = '/'



class PostDeleteView(DeleteView):
    model = Post
    template_name = 'app/post_delete.html'
    success_url = '/'
