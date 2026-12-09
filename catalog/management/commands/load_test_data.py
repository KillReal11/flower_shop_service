import os

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from catalog.models import Bouquet, BudgetInterval, Event
from shops.models import Shop

EVENT_TITLES = ["День рождения", "Свадьба", "Без повода"]
INTERVALS = [
    {"title": "До 1 000 руб", "min_price": 0, "max_price": 1000, "sort_order": 1},
    {"title": "1 000 - 5 000 руб", "min_price": 1000, "max_price": 5000, "sort_order": 2},
    {"title": "От 5 000 руб", "min_price": 5000, "max_price": 99999, "sort_order": 3},
    {"title": "Не важно", "min_price": 0, "max_price": 99999, "sort_order": 4},
]
SHOPS = [
    {"address": "ул. Пушкинская, 69", "phone": "+79111744460", "sort_order": 1},
    {"address": "ул. Жукова, 13", "phone": "+79112855571", "sort_order": 2},
    {"address": "ул. Красная, 384", "phone": "+79113966682", "sort_order": 3},
]


def get_bouquets():
    return [
        {
            "title": "Яркое солнце",
            "slug": "yarkoe-solnce",
            "description": (
                "Этот пышный букет заряжает энергией и теплом"
                " с первого взгляда. Центральный подсолнух символизирует"
                " искреннюю радость, а воздушная белая гипсофила"
                " и темная зелень добавляют композиции легкого"
                " полевого шарма. Идеальный подарок, чтобы поднять"
                " настроение без лишних слов."
            ),
            "composition": (
                "Подсолнух крупный сортовой — 1 шт.,"
                " Веточки белой гипсофилы — 5 шт., "
                "Рускус и декоративная зелень — 6 шт., "
                "Крафтовая упаковка, открытка."
            ),
            "size": "Высота — 45 см, Ширина — 30 см",
            "price": 2800.00,
            "is_recommended": True,
            "event_titles": ["День рождения", "Без повода"],
            "relative_img_path": "cardImg.jpg",
        },
        {
            "title": "Осенний джаз",
            "slug": "osennij-dzhaz",
            "description": (
                "Невероятно стильная, сочная композиция в теплых огненных тонах."
                " Экзотический синий чертополох (эрингиум)"
                " создает потрясающий контраст с пионовидными оранжевыми розами."
                " Этот букет выглядит дорого, дерзко и очень пышно"
                " — идеальный выбор для ярких личностей."
            ),
            "composition": (
                "Роза кустовая оранжевая — 7 шт., "
                "Эрингиум (чертополох синий) — 3 шт., "
                "Альстромерия — 4 шт., Зелень декоративная, "
                "дизайнерская ваза/упаковка."
            ),
            "size": "Высота — 40 см, Ширина — 35 см",
            "price": 3900.00,
            "is_recommended": True,
            "event_titles": ["День рождения", "Без повода"],
            "relative_img_path": os.path.join("catalog", "catalogBg1.jpg"),
        },
        {
            "title": "Розовый зефир",
            "slug": "rozovyj-zefir",
            "description": (
                "Композиция из стойких стабилизированных цветов и сухоцветов, "
                "которая будет радовать получателя долгие месяцы и даже годы. "
                "Нежные пастельные тона делают этот букет невероятно утонченным, "
                "уютным и романтичным. "
                "Отличный способ оставить долгую память о празднике."
            ),
            "composition": (
                "Стабилизированная мини-роза — 3 шт., "
                "Хлопок натуральный — 1 шт., Лагурус розовый — 7 шт., "
                "Гипсофила сушеная — 3 шт., Ветки лаванды, "
                "Нежно-розовая матовая упаковка, Атласная лента"
            ),
            "size": "Высота — 35 см, Ширина — 20 см",
            "price": 1500.00,
            "is_recommended": False,
            "event_titles": ["День рождения", "Без повода"],
            "relative_img_path": "recommendedBg2.jpg",
        },
        {
            "title": "Розовое облако",
            "slug": "rozovoe-oblako",
            "description": (
                "Роскошные, невероятно пышные пионы с тонким сладким ароматом."
                " Этот букет символизирует богатство, удачу и расцвет чувств. "
                "Мы дополнили его стильной стеклянной вазой, чтобы получателю "
                "не пришлось искать, куда поставить эту невероятную красоту. "
                "Главный акцент на любом торжестве."
            ),
            "composition": (
                "Пион премиум розовый — 5 шт., "
                "Стеклянная ваза-цилиндр — 1 шт., "
                "Фирменная открытка с вашими пожеланиями"
            ),
            "size": "Высота — 50 см, Ширина — 35 см",
            "price": 5200.00,
            "is_recommended": True,
            "event_titles": ["Свадьба", "День рождения"],
            "relative_img_path": "recommendedBg3.jpg",
        },
        {
            "title": "Огненный фламенко",
            "slug": "ognennyj-flamenko",
            "description": (
                "Плотный, страстный и харизматичный букет из сочных "
                "кораллово-оранжевых цветов в контрастной белоснежной бумаге. "
                "Эта композиция заявляет о себе с первого взгляда "
                "и идеально подойдет для выражения сильных чувств, "
                "годовщины или незабываемого поздравления."
            ),
            "composition": (
                "Роза сортовая коралловая — 11 шт., "
                "Калла оранжевая/декоративные акценты — 3 шт., "
                "Плотная белая дизайнерская упаковка, лента."
            ),
            "size": "Высота — 45 см, Ширина — 25 см",
            "price": 4200.00,
            "is_recommended": False,
            "event_titles": ["Свадьба", "Без повода"],
            "relative_img_path": os.path.join("catalog", "catalogBg2.jpg"),
        },
        {
            "title": "Комплимент",
            "slug": "kompliment",
            "description": (
                "Изящный полевой букет из разноцветных цветов, "
                "собранный в легком природном стиле. "
                "Прекрасное сочетание фиолетовых астр, "
                "нежной ромашковой хризантемы и свежей зелени. "
                "Идеальный и ненавязчивый способ сказать «Спасибо» или напомнить о себе."
            ),
            "composition": (
                "Хризантема ромашковая — 3 шт., Астра фиолетовая кустовая — 5 шт., "
                "Полевые травы и статица — 4 шт., Атласная лента."
            ),
            "size": "Высота — 45 см, Ширина — 25 см",
            "price": 1800.00,
            "is_recommended": False,
            "event_titles": ["День рождения", "Без повода"],
            "relative_img_path": os.path.join("catalog", "catalogBg3.jpg"),
        },
        {
            "title": "Весеннее танго",
            "slug": "vesennee-tango",
            "description": (
                "Яркие сортовые тюльпаны насыщенного малиново-розового оттенка "
                "в обрамлении свежих зеленых листьев. Букет буквально дышит свежестью, "
                "весной и молодостью. Отличный подарок на день рождения или просто "
                "как романтический сюрприз без особого повода."
            ),
            "composition": (
                "Тюльпан сортовой розовый — 15 шт., Берграс и декоративные листья — 7 шт., "
                "Лаконичная прозрачная лента."
            ),
            "size": "Высота — 40 см, Ширина — 30 см",
            "price": 2100.00,
            "is_recommended": False,
            "event_titles": ["День рождения", "Без повода"],
            "relative_img_path": os.path.join("catalog", "catalogBg4.jpg"),
        },
    ]


class Command(BaseCommand):
    help = "Наполняет базу данных тестовыми событиями, интервалами бюджета и букетами"

    def handle(self, *args, **options):
        self.stdout.write("Начало загрузки тестовых данных...")
        events = self.create_events()
        self.create_intervals()
        self.create_shops()
        self.create_bouquets(events)
        self.stdout.write(self.style.SUCCESS("Тестовые данные успешно загружены!"))

    def create_events(self):
        events = {}
        for title in EVENT_TITLES:
            event, created = Event.objects.get_or_create(title=title)
            events[title] = event
            if created:
                self.stdout.write(f"Создано событие: {title}")
        return events

    def create_intervals(self):
        for data in INTERVALS:
            interval, created = BudgetInterval.objects.get_or_create(
                title=data["title"],
                defaults={
                    "min_price": data["min_price"],
                    "max_price": data["max_price"],
                    "sort_order": data["sort_order"],
                },
            )
            if created:
                self.stdout.write(f"Создан интервал бюджета: {interval.title}")

    def create_shops(self):
        for data in SHOPS:
            shop, created = Shop.objects.get_or_create(
                address=data["address"],
                defaults={"phone": data["phone"], "sort_order": data["sort_order"]},
            )
            if created:
                self.stdout.write(f"Создан магазин: {shop.address}")

    def create_bouquets(self, events):
        img_dir = os.path.join(settings.BASE_DIR, "static", "img")
        for data in get_bouquets():
            bouquet, created = Bouquet.objects.get_or_create(
                slug=data["slug"],
                defaults={
                    "title": data["title"],
                    "description": data["description"],
                    "composition": data["composition"],
                    "size": data["size"],
                    "price": data["price"],
                    "is_recommended": data["is_recommended"],
                },
            )
            if not created:
                continue
            self.add_image(bouquet, os.path.join(img_dir, data["relative_img_path"]))
            for title in data["event_titles"]:
                if title in events:
                    bouquet.events.add(events[title])
            self.stdout.write(f"Создан букет: {bouquet.title}")

    def add_image(self, bouquet, path):
        if not os.path.exists(path):
            self.stdout.write(self.style.WARNING(f"Файл не найден по пути: {path}"))
            return
        try:
            with open(path, "rb") as file:
                bouquet.image.save(f"{bouquet.slug}.jpg", File(file), save=True)
        except OSError as error:
            self.stdout.write(
                self.style.WARNING(f"Не удалось прикрепить файл для {bouquet.title}: {error}")
            )
