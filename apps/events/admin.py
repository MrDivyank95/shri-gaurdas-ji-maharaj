from django.contrib import admin

from .models import Event, EventRegistration


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ["title", "event_type", "date", "is_live", "is_featured", "registration_required"]
    list_filter = ["event_type", "is_live", "is_featured", "registration_required", "date"]
    search_fields = ["title", "description", "venue"]
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ["is_live", "is_featured"]
    date_hierarchy = "date"


@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "event", "num_guests", "created_at"]
    list_filter = ["event", "created_at"]
    search_fields = ["name", "email"]
    date_hierarchy = "created_at"
    raw_id_fields = ["event"]
