from django.db import models
from django.utils.text import slugify


class Solution(models.Model):
    """솔루션 기본 정보"""
    SOLUTION_TYPES = [
        ("establishment", "요양원 설립 지원"),
        ("operation", "스마트 운영관리"),
        ("investment", "투자 플랫폼"),
        ("digital", "디지털 전환"),
    ]

    title = models.CharField("제목", max_length=200)
    slug = models.SlugField("URL Slug", unique=True, allow_unicode=True)
    solution_type = models.CharField("솔루션 유형", max_length=20, choices=SOLUTION_TYPES)
    subtitle = models.CharField("부제목", max_length=300)
    description = models.TextField("설명")
    hero_image = models.ImageField("대표 이미지", upload_to="solutions/", blank=True)

    # 문제-솔루션-결과 구조
    problem_statement = models.TextField("문제 정의")
    solution_overview = models.TextField("솔루션 개요")
    expected_results = models.TextField("기대 결과")

    # 가격 정보
    starting_price = models.DecimalField("시작 가격", max_digits=10, decimal_places=0, help_text="원 단위")

    created_at = models.DateTimeField("생성일", auto_now_add=True)
    updated_at = models.DateTimeField("수정일", auto_now=True)
    is_active = models.BooleanField("활성화", default=True)

    class Meta:
        verbose_name = "솔루션"
        verbose_name_plural = "솔루션"
        ordering = ["solution_type", "-created_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)


class ProcessStep(models.Model):
    """솔루션 프로세스 단계"""
    solution = models.ForeignKey(
        Solution,
        on_delete=models.CASCADE,
        related_name="process_steps",
        verbose_name="솔루션"
    )
    step_number = models.IntegerField("단계 번호")
    title = models.CharField("제목", max_length=200)
    description = models.TextField("설명")
    icon = models.CharField("아이콘 클래스", max_length=50, blank=True, help_text="아이콘 클래스명 (예: fas fa-check)")

    created_at = models.DateTimeField("생성일", auto_now_add=True)
    updated_at = models.DateTimeField("수정일", auto_now=True)

    class Meta:
        verbose_name = "프로세스 단계"
        verbose_name_plural = "프로세스 단계"
        ordering = ["solution", "step_number"]
        unique_together = ["solution", "step_number"]

    def __str__(self):
        return f"{self.solution.title} - {self.step_number}단계: {self.title}"
