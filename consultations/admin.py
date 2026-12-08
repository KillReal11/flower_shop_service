from django.contrib import admin

from .models import ConsultationRequest


@admin.register(ConsultationRequest)
class ConsultationRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "client_name", "client_phone", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("client_phone", "client_name")
    list_editable = ("status",)
    ordering = ["-created_at"]
    readonly_fields = ("created_at",)
