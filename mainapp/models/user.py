# mainapp/models/user.py

from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Custom user model extending Django's AbstractUser."""

    def __str__(self):
        return self.username