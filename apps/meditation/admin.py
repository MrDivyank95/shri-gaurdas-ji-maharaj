from django.contrib import admin

from .models import MeditationGuide


@admin.register(MeditationGuide)
class MeditationGuideAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "duration_minutes", "is_featured", "order", "created_at"]
    list_filter = ["is_featured", "created_at"]
    search_fields = ["title", "description", "content"]
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ["is_featured", "order"]
