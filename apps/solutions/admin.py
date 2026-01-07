from django.contrib import admin
from .models import Solution, ProcessStep


class ProcessStepInline(admin.TabularInline):
    model = ProcessStep
    extra = 1
    fields = ["step_number", "title", "description", "icon"]


@admin.register(Solution)
class SolutionAdmin(admin.ModelAdmin):
    list_display = ["title", "solution_type", "starting_price", "is_active", "updated_at"]
    list_filter = ["solution_type", "is_active", "created_at"]
    search_fields = ["title", "subtitle", "description"]
    list_editable = ["is_active"]
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ProcessStepInline]

    fieldsets = (
        ("기본 정보", {
            "fields": ("title", "slug", "solution_type", "subtitle", "hero_image")
        }),
        ("상세 설명", {
            "fields": ("description", "problem_statement", "solution_overview", "expected_results")
        }),
        ("가격 정보", {
            "fields": ("starting_price",)
        }),
        ("관리", {
            "fields": ("is_active",),
            "classes": ("collapse",)
        }),
    )


@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ["solution", "step_number", "title", "created_at"]
    list_filter = ["solution", "created_at"]
    search_fields = ["title", "description"]
    ordering = ["solution", "step_number"]
