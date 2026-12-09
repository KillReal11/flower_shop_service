from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class ConsultationRequest(models.Model):
    STATUS_CHOICES = [
        ("new", "Новая заявка"),
        ("processed", "Обработана"),
    ]

    client_name = models.CharField("Имя клиента", max_length=100, blank=True)
    client_phone = PhoneNumberField("Телефон для связи", region="RU")
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField("Дата заявки", auto_now_add=True)

    class Meta:
        verbose_name = "Заявка на консультацию"
        verbose_name_plural = "Заявки на консультацию"

    def __str__(self):
        return f"Консультация для {self.client_phone} ({self.get_status_display()})"
