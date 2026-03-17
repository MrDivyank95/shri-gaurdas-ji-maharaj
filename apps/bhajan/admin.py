from django.contrib import admin

from .models import Bhajan, BhajanCategory


@admin.register(BhajanCategory)
class BhajanCategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "order"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "description"]
    list_editable = ["order"]


@admin.register(Bhajan)
class BhajanAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "composer", "is_featured", "created_at"]
    list_filter = ["category", "is_featured"]
    search_fields = ["title", "lyrics", "composer"]
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ["is_featured"]
    raw_id_fields = ["category"]
