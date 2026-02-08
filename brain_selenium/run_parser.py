import os
import django
import sys
from pprint import pprint


sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brain_selenium.settings')
os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
django.setup()

from parser_app.models import Product
from parser_app.scraper_app import BrainParser


def run():
    parser = BrainParser()
    # start
    data = parser.parse_product("Apple iPhone 15 128GB Black")

    if data:
        print("\n" + "=" * 60)
        print("🚀 Save data in PostgreSQL...")

        try:
            price_val = float(data['price']) if data['price'] else 0
        except ValueError:
            price_val = 0

        # save and refresh data
        obj, created = Product.objects.update_or_create(
            code=data['code'],
            defaults={
                'name': data['full_name'],
                'brand': data['brand'],
                'price': price_val,
                'specifications': data['specs'],
                'images': data['images'],
            }
        )

        # test pprint
        print("\n" + "📋 ЗВІТ ПО ТОВАРУ:")
        print("-" * 60)

        # 1
        print(f"🔹 Повна назва товару: {obj.name}")
        print(f"🔹 Код товару:         {obj.code}")
        print(f"🔹 Виробник:           {obj.brand}")
        print(f"🔹 Кількість відгуків: {data.get('reviews', '0')}")

        # 2. Price
        print(f"🔹 Ціна звичайна:      {obj.price} грн")

        print(f"🔹 Ціна акційна:       {obj.price if 'уцінка' not in obj.name.lower() else 'Акція відсутня'}")

        # 3.
        s = obj.specifications
        print(f"🔹 Колір:              {s.get('Колір', 'Не вказано')}")
        print(f"🔹 Об'єм пам'яті:      {s.get('Вбудована пам’ять', s.get('Пам’ять', 'Не вказано'))}")
        print(f"🔹 Діагональ екрана:   {s.get('Діагональ дисплея', 'Не вказано')}")
        print(f"🔹 Роздільна здатність: {s.get('Роздільна здатність', 'Не вказано')}")

        # 4. photo
        print("\n📸 All photo:")
        pprint(obj.images, width=120)

        # 5. all specs
        print("\n⚙️ full spec:")
        pprint(obj.specifications, sort_dicts=False, indent=4)

        print("\n" + "=" * 60)
        print(f"✅ Result: {'create new data' if created else 'refresh data'}")

    else:
        print("❌ Error: no data.")


if __name__ == "__main__":
    run()