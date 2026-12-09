from django.contrib import admin

from .models import Order, PromoCode


@admin.register(PromoCode)
class PromoCodeAdmin(admin.ModelAdmin):
    list_display = ("code", "discount_percentage", "is_active", "valid_until")
    list_filter = ("is_active",)
    search_fields = ("code",)
    list_editable = ("is_active",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "client_name",
        "client_phone",
        "bouquet",
        "total_price",
        "status",
        "created_at",
        "is_paid",
    )
    list_filter = ("status", "created_at")
    search_fields = ("client_name", "client_phone", "delivery_address")
    readonly_fields = ("created_at",)
    ordering = ["-created_at"]
    list_editable = ("status",)
