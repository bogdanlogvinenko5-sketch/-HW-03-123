# Создайте файл news/management/commands/setup_groups.py

from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from news.models import Post


class Command(BaseCommand):
    help = 'Создает группы common и authors с правами доступа'

    def handle(self, *args, **kwargs):
        # Создаем группы
        common_group, _ = Group.objects.get_or_create(name='common')
        authors_group, _ = Group.objects.get_or_create(name='authors')

        # Получаем content type для модели Post
        post_content_type = ContentType.objects.get_for_model(Post)

        # Получаем кастомные права
        create_permission = Permission.objects.get(
            codename='create_post',
            content_type=post_content_type,
        )
        edit_permission = Permission.objects.get(
            codename='edit_post',
            content_type=post_content_type,
        )

        # Добавляем права группе authors
        authors_group.permissions.add(create_permission, edit_permission)

        self.stdout.write(
            self.style.SUCCESS('Группы и права успешно настроены!')
        )