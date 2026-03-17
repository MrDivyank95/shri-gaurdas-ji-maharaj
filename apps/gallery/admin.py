from django.contrib import admin

from .models import GalleryCategory, Photo, Video


@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "description"]


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "event_name", "date", "is_featured", "created_at"]
    list_filter = ["category", "is_featured", "date"]
    search_fields = ["title", "description", "event_name"]
    date_hierarchy = "date"
    raw_id_fields = ["category"]


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "date", "is_featured", "created_at"]
    list_filter = ["category", "is_featured", "date"]
    search_fields = ["title", "description"]
    date_hierarchy = "date"
    raw_id_fields = ["category"]
