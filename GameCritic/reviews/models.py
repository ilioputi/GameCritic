import uuid
from django.db import models
from django.utils.text import slugify

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата изменения")

    class Meta:
        abstract = True  # Не создаёт таблицу в БД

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