from django.contrib import admin

from .models import Donation, DonationCause


@admin.register(DonationCause)
class DonationCauseAdmin(admin.ModelAdmin):
    list_display = ["name", "goal_amount", "current_amount", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["name", "description"]
    list_editable = ["is_active"]


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ["donor_name", "email", "amount", "cause", "is_anonymous", "created_at"]
    list_filter = ["cause", "is_anonymous", "created_at"]
    search_fields = ["donor_name", "email"]
    date_hierarchy = "created_at"
    raw_id_fields = ["cause"]
