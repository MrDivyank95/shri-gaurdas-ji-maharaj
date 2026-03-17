from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True)
    author = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to="books/covers/", blank=True, null=True)
    publication_year = models.PositiveIntegerField(blank=True, null=True)
    isbn = models.CharField(max_length=20, blank=True)
    purchase_url = models.URLField(blank=True)
    pdf_preview = models.FileField(upload_to="books/previews/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self):
        return f"{self.title} by {self.author}"
