from django.contrib import admin
from .models import SiteSettings, PartnerLogo


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ["site_name", "contact_phone", "contact_email", "updated_at"]
    fieldsets = (
        ("기본 정보", {
            "fields": ("site_name", "site_tagline", "address")
        }),
        ("연락처", {
            "fields": ("contact_phone", "contact_email")
        }),
        ("SNS", {
            "fields": ("facebook_url", "linkedin_url", "youtube_url"),
            "classes": ("collapse",)
        }),
        ("신뢰 지표", {
            "fields": ("total_facilities", "permit_reduction", "investment_match_rate")
        }),
    )


@admin.register(PartnerLogo)
class PartnerLogoAdmin(admin.ModelAdmin):
    list_display = ["name", "order", "is_active", "created_at"]
    list_filter = ["is_active", "created_at"]
    search_fields = ["name"]
    list_editable = ["order", "is_active"]
    ordering = ["order", "-created_at"]
