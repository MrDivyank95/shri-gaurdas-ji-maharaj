from django.contrib import admin

from .models import Teaching, TeachingCategory


@admin.register(TeachingCategory)
class TeachingCategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "order"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "description"]
    list_editable = ["order"]


@admin.register(Teaching)
class TeachingAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "date", "is_featured", "created_at"]
    list_filter = ["category", "is_featured", "date"]
    search_fields = ["title", "description"]
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ["is_featured"]
    date_hierarchy = "date"
    raw_id_fields = ["category"]
