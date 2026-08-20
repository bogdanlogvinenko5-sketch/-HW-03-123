# Установка зависимостей
pip install django django-allauth

# Миграции
python manage.py makemigrations
python manage.py migrate

# Создание суперпользователя
python manage.py createsuperuser

# Настройка групп и прав
python manage.py setup_groups

# Запуск сервера
python manage.py runserver