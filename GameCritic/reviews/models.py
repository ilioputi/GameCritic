import uuid
from django.conf import settings
from django.db import models
from django.utils.text import slugify
from django.contrib.auth import get_user_model

User = get_user_model()
class Review(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    game = models.ForeignKey('Game', on_delete=models.CASCADE, related_name='reviews')  # пример
    title = models.CharField(max_length=200)
    body = models.TextField()
    rating = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)  # <-- db_index
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['author', 'created_at']),  # <-- композитный индекс
        ]
class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата изменения")

    class Meta:
        abstract = True  # Не создаёт таблицу в БД
class Review(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,      # указатель на модель пользователя из настроек
        on_delete=models.CASCADE,      # каскадное удаление обзоров при удалении пользователя
        related_name='reviews',        # имя для обратного менеджера (user.reviews.all())
        verbose_name='Автор'           # человекочитаемое имя поля
    )

class Review(TimeStampedModel):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID"
    )
    title = models.CharField(
        max_length=255,
        verbose_name="Название игры"
    )
    slug = models.SlugField(
        max_length=255,
        unique=True,
        allow_unicode=True,  # Поддержка кириллицы
        verbose_name="URL-слаг"
    )
    content = models.TextField(verbose_name="Текст обзора")
    is_published = models.BooleanField(
        default=True,
        verbose_name="Статус публикации"
    )

    def save(self, *args, **kwargs):
        if not self.slug:  # Если слаг пустой
            self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)  # Вызываем родительский save

    class Meta:
        verbose_name = "Обзор"
        verbose_name_plural = "Обзоры"

    def __str__(self):
        return self.title