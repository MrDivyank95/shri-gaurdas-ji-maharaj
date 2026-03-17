from django.db import models


class BhajanCategory(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "Bhajan Categories"

    def __str__(self):
        return self.name


class Bhajan(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True)
    category = models.ForeignKey(
        BhajanCategory, on_delete=models.CASCADE, related_name="bhajans"
    )
    lyrics = models.TextField(blank=True)
    youtube_url = models.URLField(blank=True)
    audio_file = models.FileField(upload_to="bhajans/audio/", blank=True, null=True)
    thumbnail = models.ImageField(upload_to="bhajans/thumbnails/", blank=True, null=True)
    composer = models.CharField(max_length=200, blank=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
