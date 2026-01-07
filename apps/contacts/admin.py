from django.contrib import admin
from .models import ConsultationRequest


@admin.register(ConsultationRequest)
class ConsultationRequestAdmin(admin.ModelAdmin):
    list_display = ["name", "interest_area", "region", "phone", "is_processed", "created_at"]
    list_filter = ["is_processed", "interest_area", "created_at"]
    search_fields = ["name", "email", "phone", "region", "message"]
    list_editable = ["is_processed"]
    readonly_fields = ["created_at", "processed_at"]
    date_hierarchy = "created_at"

    fieldsets = (
        ("신청자 정보", {
            "fields": ("name", "phone", "email", "region")
        }),
        ("상담 내용", {
            "fields": ("interest_area", "message")
        }),
        ("처리 상태", {
            "fields": ("is_processed", "processed_at", "notes")
        }),
        ("메타 정보", {
            "fields": ("created_at",),
            "classes": ("collapse",)
        }),
    )

    actions = ["mark_as_processed"]

    def mark_as_processed(self, request, queryset):
        for obj in queryset:
            obj.mark_as_processed()
        self.message_user(request, f"{queryset.count()}건의 상담 신청을 처리 완료로 표시했습니다.")
    mark_as_processed.short_description = "선택된 상담 신청을 처리 완료로 표시"
