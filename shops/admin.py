from django.contrib import admin

from .models import Shop


@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    list_display = ("address", "phone", "sort_order")
    list_editable = ("sort_order",)
    search_fields = ("address", "phone")
    ordering = ["sort_order", "id"]
