from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

from catalog.models import Bouquet


class PromoCode(models.Model):
    code = models.CharField("Промокод", max_length=50, unique=True)
    discount_percentage = models.PositiveIntegerField(
        "Скидка в процентах",
        validators=[MinValueValidator(1), MaxValueValidator(100)],
    )
    is_active = models.BooleanField("Активен", default=True)
    valid_until = models.DateTimeField("Действует до", blank=True, null=True)

    class Meta:
        verbose_name = "Промокод"
        verbose_name_plural = "Промокоды"

    def __str__(self):
        return f"{self.code} (-{self.discount_percentage}%)"


class Order(models.Model):
    STATUS_CHOICES = [
        ("new", "Новый"),
        ("accepted", "Принят флористом"),
        ("delivery", "В доставке"),
        ("completed", "Выполнен"),
    ]

    bouquet = models.ForeignKey(
        Bouquet,
        verbose_name="Заказанный букет",
        on_delete=models.SET_NULL,
        null=True,
    )
    client_name = models.CharField("Имя клиента", max_length=100)
    client_phone = PhoneNumberField("Телефон клиента", region="RU")
    delivery_address = models.TextField("Адрес доставки")
    delivery_time = models.CharField("Время доставки", max_length=100)
    client_email = models.EmailField("E-mail клиента", blank=True, null=True)
    is_paid = models.BooleanField("Оплачен", default=False)
    promocode = models.ForeignKey(
        PromoCode,
        verbose_name="Примененный промокод",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )
    total_price = models.DecimalField("Итоговая стоимость", max_digits=10, decimal_places=2)
    status = models.CharField("Статус заказа", max_length=20, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

    def __str__(self):
        return f"Заказ #{self.id} от {self.client_name}"
