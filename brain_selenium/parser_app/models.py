from django.db import models


class Product(models.Model):
    code = models.CharField(max_length=50, unique=True, verbose_name="Артикул")

    name = models.CharField(max_length=500, verbose_name="Назва товару")

    brand = models.CharField(max_length=100, blank=True, null=True, verbose_name="Бренд")

    price = models.DecimalField(max_digits=12, decimal_places=2, default=0.00, verbose_name="Ціна")

    #  (specs)
    specifications = models.JSONField(default=dict, blank=True, verbose_name="Характеристики")

    images = models.JSONField(default=list, blank=True, verbose_name="Зображення")

    reviews_count = models.IntegerField(default=0, verbose_name="Кількість відгуків")

    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товари"

    def __str__(self):
        return f"{self.name} ({self.code})"