from django.db import models


class AshramInfo(models.Model):
    name = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    history = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    image = models.ImageField(upload_to="ashram/", blank=True, null=True)
    address = models.TextField(blank=True)

    class Meta:
        verbose_name = "Ashram Info"
        verbose_name_plural = "Ashram Info"

    def __str__(self):
        return self.name


class GuruParampara(models.Model):
    name = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True)
    title = models.CharField(max_length=300, blank=True)
    biography = models.TextField(blank=True)
    image = models.ImageField(upload_to="ashram/guru-parampara/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    period = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["order"]
        verbose_name = "Guru Parampara"
        verbose_name_plural = "Guru Parampara"

    def __str__(self):
        return self.name
