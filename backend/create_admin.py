import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', '123456')

# پیدا کردن کاربر یا ساختن آن
user = User.objects.filter(username=username).first()

if not user:
    user = User(username=username, email=email)
    print(f"Creating new superuser: {username}")
else:
    print(f"Updating existing user: {username}")

# اعمال اجباری رمز عبور و دسترسی‌های کامل ادمین
user.set_password(password)
user.is_staff = True
user.is_superuser = True
user.is_active = True
user.save()

print(f"Admin user {username} is completely ready.")