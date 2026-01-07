from django.contrib import admin
from .models import CompanyInfo, TeamMember, Milestone


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ["company_name", "ceo_name", "phone", "email", "updated_at"]

    fieldsets = (
        ("회사 기본 정보", {
            "fields": ("company_name", "company_name_en", "established_date", "ceo_name")
        }),
        ("회사 소개", {
            "fields": ("vision", "mission", "description")
        }),
        ("연락처", {
            "fields": ("address", "phone", "fax", "email")
        }),
        ("사업자 정보", {
            "fields": ("business_number",),
            "classes": ("collapse",)
        }),
    )


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ["name", "title", "role", "order", "is_active", "created_at"]
    list_filter = ["role", "is_active", "created_at"]
    search_fields = ["name", "title", "bio"]
    list_editable = ["order", "is_active"]
    ordering = ["order", "-created_at"]

    fieldsets = (
        ("기본 정보", {
            "fields": ("name", "role", "title", "photo")
        }),
        ("소개", {
            "fields": ("bio",)
        }),
        ("연락처", {
            "fields": ("email", "linkedin_url"),
            "classes": ("collapse",)
        }),
        ("설정", {
            "fields": ("order", "is_active")
        }),
    )


@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    list_display = ["date", "title", "is_major", "created_at"]
    list_filter = ["is_major", "date"]
    search_fields = ["title", "description"]
    date_hierarchy = "date"
    list_editable = ["is_major"]
    ordering = ["-date"]
