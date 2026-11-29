import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

# خواندن مقادیر از محیط و حذف فاصله‌های اضافی
username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin').strip()
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com').strip()
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', '123456').strip()

print("=========================================")
print(f"Attempting to create/update admin with:")
print(f"Username: '{username}'")
print(f"Email: '{email}'")
print(f"Password: '{password}'")
print("=========================================")

# آپدیت یا ساخت کاربر
user, created = User.objects.update_or_create(
    username=username,
    defaults={
        'email': email,
        'is_staff': True,
        'is_superuser': True,
        'is_active': True,
    }
)

# تنظیم اجباری رمز عبور
user.set_password(password)
user.save()

if created:
    print(f"✅ New superuser '{username}' created successfully.")
else:
    print(f"✅ Existing user '{username}' updated with new password and staff permissions.")