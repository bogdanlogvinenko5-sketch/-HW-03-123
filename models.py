# news/models.py

from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):
    POST_TYPES = [
        ('news', 'Новость'),
        ('article', 'Статья'),
    ]

    title = models.CharField(max_length=255, verbose_name='Заголовок')
    text = models.TextField(verbose_name='Текст')
    post_type = models.CharField(
        max_length=10,
        choices=POST_TYPES,
        default='news',
        verbose_name='Тип поста'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts',
        verbose_name='Автор'
    )

    class Meta:
        permissions = [
            ('create_post', 'Может создавать посты'),
            ('edit_post', 'Может редактировать посты'),
        ]

    def __str__(self):
        return self.title