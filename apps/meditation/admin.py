from django.contrib import admin

from .models import MeditationGuide


@admin.register(MeditationGuide)
class MeditationGuideAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "duration", "difficulty", "is_published", "order", "created_at"]
    list_filter = ["difficulty", "is_published", "created_at"]
    search_fields = ["title", "description", "content"]
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ["is_published", "order"]
