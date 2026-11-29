import os
import django
from django.db import IntegrityError

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', '123456')

try:
    # اگر کاربر با این نام کاربری وجود داشته باشد، آپدیت می‌شود. در غیر این صورت ساخته می‌شود.
    user, created = User.objects.update_or_create(
        username=username,
        defaults={
            'email': email,
            'is_staff': True,
            'is_superuser': True,
            'is_active': True,
        }
    )
    user.set_password(password)
    user.save()
    print(f"[OK] Admin user '{username}' created/updated successfully.")
except IntegrityError:
    # اگر خطای تکراری بودن ایمیل داد، کاربر را با ایمیل پیدا کرده و نام کاربری را اصلاح می‌کنیم
    user = User.objects.get(email=email)
    user.username = username
    user.set_password(password)
    user.is_staff = True
    user.is_superuser = True
    user.is_active = True
    user.save()
    print(f"[OK] Admin user updated via email fallback.")