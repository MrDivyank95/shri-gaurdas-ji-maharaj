from django.contrib import admin

from .models import Temple


@admin.register(Temple)
class TempleAdmin(admin.ModelAdmin):
    list_display = ["name", "location", "order", "created_at"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "location", "description", "history", "significance"]
    list_editable = ["order"]
