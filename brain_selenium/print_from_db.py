import os
import django

# Налаштування оточення Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brain_selenium.settings')
django.setup()

from parser_app.models import BrainProduct


def display_latest_product():
    product = BrainProduct.objects.order_by('-created_at').first()

    if not product:
        print("❌ У базі даних поки що немає жодного товару.")
        return

    specs = product.specifications

    print("\n" + "=" * 80)
    print(f"1.  Повна назва: {product.name}")
    print(f"2.  Колір: {specs.get('Колір', 'Не знайдено')}")

    memory = specs.get("Вбудована пам'ять", specs.get("Вбудована пам’ять", "Не знайдено"))
    print(f"3.  Об'єм пам'яті: {memory}")

    print(f"4.  Виробник: {product.brand}")
    print(f"5.  Ціна звичайна: {product.price} грн")


    print(f"6.  Ціна акційна: {product.price if 'акція' in product.name.lower() else 'Немає'}")

    print(f"7.  Всі фото (список посилань): {product.images_urls}")
    print(f"8.  Код товару: {product.code}")
    print(f"9.  Кількість відгуків: {product.reviews_count}")
    print(f"10. Діагональ екрану: {specs.get('Діагональ екрану', 'Не знайдено')}")
    print(f"11. Роздільна здатність: {specs.get('Роздільна здатність екрану', 'Не знайдено')}")
    print(f"12. Характеристики товару (словник): {specs}")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    display_latest_product()