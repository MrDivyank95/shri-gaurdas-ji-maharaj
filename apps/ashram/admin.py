from django.contrib import admin

from .models import AshramInfo, GuruParampara


@admin.register(AshramInfo)
class AshramInfoAdmin(admin.ModelAdmin):
    list_display = ["name", "address"]
    ordering = ["name"]
    fieldsets = (
        (None, {"fields": ("name", "description", "image", "address")}),
        ("Details", {"fields": ("history", "mission", "vision")}),
    )


@admin.register(GuruParampara)
class GuruParamparaAdmin(admin.ModelAdmin):
    list_display = ["name", "title", "period", "order"]
    prepopulated_fields = {"slug": ("name",)}
    ordering = ["order"]
    list_editable = ["order"]
