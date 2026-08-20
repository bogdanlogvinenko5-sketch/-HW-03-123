# news/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import (
    ListView, DetailView,
    CreateView, UpdateView
)
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm


class PostListView(ListView):
    model = Post
    template_name = 'news/post_list.html'
    context_object_name = 'posts'
    ordering = '-created_at'


class PostDetailView(DetailView):
    model = Post
    template_name = 'news/post_detail.html'
    context_object_name = 'post'


class PostCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'news/post_form.html'
    permission_required = ('news.create_post',)

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})


class PostUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'news/post_form.html'
    permission_required = ('news.edit_post',)

    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})


# Представление для редактирования профиля с проверкой аутентификации
class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    """Редактирование профиля — только для аутентифицированных пользователей"""
    model = User
    fields = ['first_name', 'last_name', 'email']
    template_name = 'news/profile_edit.html'
    success_url = reverse_lazy('post_list')

    def get_object(self, queryset=None):
        # Возвращает текущего пользователя
        return self.request.user


# Представление для "стать автором"
from django.contrib.auth.decorators import login_required
from django.contrib import messages


@login_required
def become_author(request):
    """Добавляет пользователя в группу authors"""
    authors_group = Group.objects.get(name='authors')
    request.user.groups.add(authors_group)
    messages.success(request, 'Вы стали автором!')
    return redirect('post_list')