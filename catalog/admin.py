from django.contrib import admin
from django.utils.html import mark_safe

from .models import Bouquet, BudgetInterval, Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title",)
    search_fields = ("title",)


@admin.register(Bouquet)
class BouquetAdmin(admin.ModelAdmin):
    list_display = ("title", "price", "is_recommended", "slug")
    list_filter = ("is_recommended", "events")
    search_fields = ("title", "description")
    list_editable = ("is_recommended",)
    filter_horizontal = ("events",)
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("image_preview",)

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(
                f'<img src="{obj.image.url}" style="max-width: 200px; max-height: 200px;" />'
            )
        return "Нет фото"

    image_preview.short_description = "Предпросмотр"


@admin.register(BudgetInterval)
class BudgetIntervalAdmin(admin.ModelAdmin):
    list_display = ("title", "min_price", "max_price", "sort_order")
    list_editable = ("sort_order",)
    ordering = ["sort_order"]
