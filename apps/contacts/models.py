from django.db import models
from django.utils import timezone


class ConsultationRequest(models.Model):
    """상담 신청"""
    INTEREST_AREAS = [
        ("establishment", "요양원 설립"),
        ("operation", "운영 관리"),
        ("investment", "투자"),
        ("other", "기타"),
    ]

    # 기본 정보
    name = models.CharField("이름", max_length=100)
    phone = models.CharField("전화번호", max_length=20)
    email = models.EmailField("이메일")
    interest_area = models.CharField("관심 분야", max_length=20, choices=INTEREST_AREAS)
    region = models.CharField("지역", max_length=100, help_text="예: 서울특별시, 경기도 성남시")
    message = models.TextField("문의 내용")

    # 관리
    is_processed = models.BooleanField("처리 완료", default=False)
    processed_at = models.DateTimeField("처리 시각", null=True, blank=True)
    notes = models.TextField("관리자 메모", blank=True)

    created_at = models.DateTimeField("신청일", auto_now_add=True)

    class Meta:
        verbose_name = "상담 신청"
        verbose_name_plural = "상담 신청"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.get_interest_area_display()} ({self.created_at.strftime('%Y-%m-%d')})"

    def mark_as_processed(self):
        """상담을 처리 완료로 표시"""
        self.is_processed = True
        self.processed_at = timezone.now()
        self.save()
