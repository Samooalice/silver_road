from django.db import models


class CompanyInfo(models.Model):
    """회사 정보"""
    company_name = models.CharField("회사명", max_length=100, default="㈜실버로드")
    company_name_en = models.CharField("회사명 (영문)", max_length=100, default="Silverroad Inc.")
    established_date = models.DateField("설립일")
    ceo_name = models.CharField("대표이사", max_length=100)

    # 회사 소개
    vision = models.TextField("비전")
    mission = models.TextField("미션")
    description = models.TextField("회사 소개")

    # 연락처
    address = models.TextField("주소")
    phone = models.CharField("대표 전화", max_length=20)
    fax = models.CharField("팩스", max_length=20, blank=True)
    email = models.EmailField("대표 이메일")

    # 사업자 정보
    business_number = models.CharField("사업자등록번호", max_length=20, blank=True)

    created_at = models.DateTimeField("생성일", auto_now_add=True)
    updated_at = models.DateTimeField("수정일", auto_now=True)

    class Meta:
        verbose_name = "회사 정보"
        verbose_name_plural = "회사 정보"

    def __str__(self):
        return self.company_name


class TeamMember(models.Model):
    """팀원 소개"""
    ROLE_CHOICES = [
        ("ceo", "대표이사"),
        ("cto", "기술이사"),
        ("coo", "운영이사"),
        ("manager", "팀장"),
        ("staff", "팀원"),
    ]

    name = models.CharField("이름", max_length=100)
    role = models.CharField("직책", max_length=20, choices=ROLE_CHOICES)
    title = models.CharField("직함", max_length=100, help_text="예: 대표이사, CTO")
    bio = models.TextField("소개")
    photo = models.ImageField("사진", upload_to="team/", blank=True)

    # 연락처 (선택)
    email = models.EmailField("이메일", blank=True)
    linkedin_url = models.URLField("링크드인", blank=True)

    order = models.IntegerField("정렬 순서", default=0)
    is_active = models.BooleanField("활성화", default=True)

    created_at = models.DateTimeField("생성일", auto_now_add=True)
    updated_at = models.DateTimeField("수정일", auto_now=True)

    class Meta:
        verbose_name = "팀원"
        verbose_name_plural = "팀원"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return f"{self.name} ({self.title})"


class Milestone(models.Model):
    """회사 연혁"""
    date = models.DateField("날짜")
    title = models.CharField("제목", max_length=200)
    description = models.TextField("내용")
    is_major = models.BooleanField("주요 이정표", default=False, help_text="중요한 이정표 표시")

    created_at = models.DateTimeField("생성일", auto_now_add=True)
    updated_at = models.DateTimeField("수정일", auto_now=True)

    class Meta:
        verbose_name = "연혁"
        verbose_name_plural = "연혁"
        ordering = ["-date"]

    def __str__(self):
        return f"{self.date.strftime('%Y.%m')} - {self.title}"
