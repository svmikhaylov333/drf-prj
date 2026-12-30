from django.db import models


class Course(models.Model):
    title = models.CharField(
        max_length=50, verbose_name="Название курса", help_text="Укажите название курса"
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Описание курса",
        help_text="Укажите описание курса",
    )
    preview = models.ImageField(
        upload_to="materials/img/",
        blank=True,
        null=True,
        verbose_name="Превью",
        help_text="Вставьте фото",
    )

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"

    def __str__(self):
        return self.title


class Lesson(models.Model):
    title = models.CharField(
        max_length=50, verbose_name="Название урока", help_text="Укажите название урока"
    )
    course = models.ForeignKey(
        Course,
        related_name="lessons",
        on_delete=models.SET_NULL,
        verbose_name="Курс",
        blank=True,
        null=True,
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Описание урока",
        help_text="Укажите описание урока",
    )
    preview = models.ImageField(
        upload_to="materials/img/",
        blank=True,
        null=True,
        verbose_name="Превью",
        help_text="Вставьте фото",
    )
    video_url = models.URLField(
        max_length=500,
        blank=True,
        null=True,
        verbose_name="Ссылка на видео",
        help_text="Вставьте ссылку на урок",
    )

    class Meta:
        verbose_name = "Урок"
        verbose_name_plural = "Уроки"

    def __str__(self):
        return self.title
