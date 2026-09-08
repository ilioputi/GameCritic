from django.db import models
from django.conf import settings


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    avatar = models.ImageField(
        upload_to='users/avatars/%Y/%m/',
        blank=True,
        null=True,
    )
    bio = models.TextField(
        blank=True,
        max_length=500,
    )

    def __str__(self):
        return f'Профиль {self.user.username}'