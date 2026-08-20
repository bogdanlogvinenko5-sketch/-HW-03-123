# В settings.py добавьте:

SOCIALACCOUNT_PROVIDERS = {
    'yandex': {
        'APP': {
            'client_id': 'YOUR_YANDEX_CLIENT_ID',
            'secret': 'YOUR_YANDEX_CLIENT_SECRET',
            'key': ''
        }
    }
}

# Для получения credentials:
# 1. Зайдите на https://oauth.yandex.ru/
# 2. Создайте приложение
# 3. Получите Client ID и Client Secret
# 4. Укажите redirect URI: http://localhost:8000/accounts/yandex/login/callback/