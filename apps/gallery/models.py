from django.db import models


class GalleryCategory(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Gallery Categories"

    def __str__(self):
        return self.name


class Photo(models.Model):
    title = models.CharField(max_length=300)
    image = models.ImageField(upload_to="gallery/photos/")
    category = models.ForeignKey(
        GalleryCategory, on_delete=models.CASCADE, related_name="photos"
    )
    description = models.TextField(blank=True)
    event_name = models.CharField(max_length=300, blank=True)
    date = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return self.title


class Video(models.Model):
    title = models.CharField(max_length=300)
    youtube_url = models.URLField()
    thumbnail = models.ImageField(upload_to="gallery/video-thumbnails/", blank=True, null=True)
    category = models.ForeignKey(
        GalleryCategory, on_delete=models.CASCADE, related_name="videos"
    )
    description = models.TextField(blank=True)
    date = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return self.title
