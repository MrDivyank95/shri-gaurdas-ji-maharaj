from django.db import models


class TeachingCategory(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="teachings/categories/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "Teaching Categories"

    def __str__(self):
        return self.name


class Teaching(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True)
    category = models.ForeignKey(
        TeachingCategory, on_delete=models.CASCADE, related_name="teachings"
    )
    description = models.TextField(blank=True)
    youtube_url = models.URLField(blank=True)
    thumbnail = models.ImageField(upload_to="teachings/thumbnails/", blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return self.title
