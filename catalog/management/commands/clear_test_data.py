from django.core.management.base import BaseCommand

from catalog.management.commands.load_test_data import (
    EVENT_TITLES,
    INTERVALS,
    SHOPS,
    get_bouquets,
)
from catalog.models import Bouquet, BudgetInterval, Event
from shops.models import Shop


class Command(BaseCommand):
    help = "Удаляет тестовые данные, созданные командой load_test_data"

    def handle(self, *args, **options):
        bouquet_slugs = [bouquet["slug"] for bouquet in get_bouquets()]
        interval_titles = [interval["title"] for interval in INTERVALS]
        shop_addresses = [shop["address"] for shop in SHOPS]

        bouquets = Bouquet.objects.filter(slug__in=bouquet_slugs).count()
        intervals = BudgetInterval.objects.filter(title__in=interval_titles).count()
        events = Event.objects.filter(title__in=EVENT_TITLES).count()
        shops = Shop.objects.filter(address__in=shop_addresses).count()

        Bouquet.objects.filter(slug__in=bouquet_slugs).delete()
        BudgetInterval.objects.filter(title__in=interval_titles).delete()
        Event.objects.filter(title__in=EVENT_TITLES).delete()
        Shop.objects.filter(address__in=shop_addresses).delete()

        self.stdout.write(
            self.style.SUCCESS(
                "Удалено записей: "
                f"букеты {bouquets}, интервалы {intervals}, события {events}, магазины {shops}"
            )
        )
