from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import ContactMessage, SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Singleton-style admin for site-wide settings."""

    list_display = ["site_name", "contact_email", "contact_phone"]
    fieldsets = (
        (None, {"fields": ("site_name", "tagline")}),
        (_("Hero Section"), {"fields": ("hero_image", "hero_title", "hero_subtitle")}),
        (_("About"), {"fields": ("about_text", "featured_message")}),
        (_("Contact"), {"fields": ("contact_email", "contact_phone", "address")}),
        (_("Social Links"), {"fields": ("youtube_channel_url", "facebook_url", "instagram_url", "twitter_url")}),
    )

    def has_add_permission(self, request):
        """Allow only one SiteSettings instance (singleton)."""
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        """Prevent deletion of the singleton."""
        return False


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "subject", "created_at", "is_read"]
    list_filter = ["is_read", "created_at"]
    search_fields = ["name", "email", "subject", "message"]
    list_editable = ["is_read"]
    readonly_fields = ["name", "email", "phone", "subject", "message", "created_at"]
    date_hierarchy = "created_at"
