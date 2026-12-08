from django.core.management.base import BaseCommand

from catalog.management.commands.load_test_data import EVENT_TITLES, INTERVALS, get_bouquets
from catalog.models import Bouquet, BudgetInterval, Event


class Command(BaseCommand):
    help = "Удаляет тестовые данные, созданные командой load_test_data"

    def handle(self, *args, **options):
        bouquet_slugs = [bouquet["slug"] for bouquet in get_bouquets()]
        interval_titles = [interval["title"] for interval in INTERVALS]

        bouquets = Bouquet.objects.filter(slug__in=bouquet_slugs).count()
        intervals = BudgetInterval.objects.filter(title__in=interval_titles).count()
        events = Event.objects.filter(title__in=EVENT_TITLES).count()

        Bouquet.objects.filter(slug__in=bouquet_slugs).delete()
        BudgetInterval.objects.filter(title__in=interval_titles).delete()
        Event.objects.filter(title__in=EVENT_TITLES).delete()

        self.stdout.write(
            self.style.SUCCESS(
                "Удалено записей: "
                f"букеты {bouquets}, интервалы {intervals}, события {events}"
            )
        )
