from django.core.validators import MinValueValidator
from django.db import models


def _split_items(text):
    return [part.strip() for part in text.split(",") if part.strip()]


class Event(models.Model):
    title = models.CharField("Название события", max_length=100)

    class Meta:
        verbose_name = "Событие"
        verbose_name_plural = "События"

    def __str__(self):
        return self.title


class Bouquet(models.Model):
    title = models.CharField("Название букета", max_length=200)
    slug = models.SlugField("URL-слаг", unique=True)
    description = models.TextField("Описание букета (причина)")
    composition = models.TextField("Состав букета")
    size = models.CharField(
        "Размер букета",
        max_length=100,
        help_text="Например: 'Высота 50см, Ширина 30см'",
        default="Стандартный",
    )
    price = models.DecimalField(
        "Цена",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    image = models.ImageField("Фото букета", upload_to="bouquets/")
    events = models.ManyToManyField(
        Event,
        verbose_name="Подходит для событий",
        related_name="bouquets",
    )
    is_recommended = models.BooleanField("Рекомендованный", default=False)

    class Meta:
        verbose_name = "Букет"
        verbose_name_plural = "Букеты"

    def __str__(self):
        return self.title

    @property
    def composition_items(self):
        return _split_items(self.composition)

    @property
    def size_items(self):
        return _split_items(self.size)


class BudgetInterval(models.Model):
    title = models.CharField("Название интервала", max_length=100)
    min_price = models.DecimalField("Минимальная цена", max_digits=10, decimal_places=2, default=0)
    max_price = models.DecimalField(
        "Максимальная цена",
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
    )
    sort_order = models.PositiveIntegerField("Порядок сортировки", default=0)

    class Meta:
        verbose_name = "Интервал бюджета"
        verbose_name_plural = "Интервалы бюджета"
        ordering = ["sort_order"]

    def __str__(self):
        return self.title
