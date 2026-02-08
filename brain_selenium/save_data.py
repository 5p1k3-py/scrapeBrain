import os
import django

# setting django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brain_selenium.settings')
django.setup()

from parser_app.models import BrainProduct
from selenium_parser import start_brain_parser


def run():
    print("🛰️ Start parser...")
    data = start_brain_parser()

    if data:
        # Сохранение в Postgres
        obj, created = BrainProduct.objects.update_or_create(
            code=data['code'],
            defaults={
                'name': data['full_name'],
                'brand': data['brand'],
                'price': float(data['price'].replace(' ', '')),
                'reviews_count': int(data['reviews']),
                'specifications': data['specs'],
                'images_urls': list(set(data['images']))
            }
        )
        if created:
            print(f"✅ Create: {obj.name}")
        else:
            print(f"🔄 Refresh: {obj.name}")
    else:
        print("❌ No data")


if __name__ == "__main__":
    run()