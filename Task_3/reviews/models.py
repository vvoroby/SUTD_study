from django.db import models


class Review(models.Model):
    full_name = models.CharField("ФИО", max_length=255)
    email = models.EmailField("email")
    text = models.TextField("Текст отзыва")
    is_verified = models.BooleanField("Проверено", default=False)

    class Meta:
        verbose_name = "Запись в книге отзывов"
        verbose_name_plural = "Записи в книге отзывов"
        ordering = ("-id",)

    def __str__(self):
        return f"{self.full_name}: {self.text[:50]}"
