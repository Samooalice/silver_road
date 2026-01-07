from django.db import models


class SiteSettings(models.Model):
    """사이트 전역 설정"""
    site_name = models.CharField("사이트명", max_length=100, default="실버로드")
    site_tagline = models.CharField("태그라인", max_length=200)
    contact_email = models.EmailField("연락 이메일")
    contact_phone = models.CharField("연락 전화", max_length=20)
    address = models.TextField("주소")

    # SNS
    facebook_url = models.URLField("페이스북 URL", blank=True)
    linkedin_url = models.URLField("링크드인 URL", blank=True)
    youtube_url = models.URLField("유튜브 URL", blank=True)

    # 신뢰 지표
    total_facilities = models.IntegerField("전국 시설 수", default=27000)
    permit_reduction = models.IntegerField("인허가 기간 단축율 (%)", default=65)
    investment_match_rate = models.IntegerField("투자 매칭 성공률 (%)", default=78)

    created_at = models.DateTimeField("생성일", auto_now_add=True)
    updated_at = models.DateTimeField("수정일", auto_now=True)

    class Meta:
        verbose_name = "사이트 설정"
        verbose_name_plural = "사이트 설정"

    def __str__(self):
        return self.site_name


class PartnerLogo(models.Model):
    """파트너 로고"""
    name = models.CharField("파트너명", max_length=100)
    logo = models.ImageField("로고", upload_to="partners/")
    url = models.URLField("웹사이트 URL", blank=True)
    order = models.IntegerField("정렬 순서", default=0)
    is_active = models.BooleanField("활성화", default=True)

    created_at = models.DateTimeField("생성일", auto_now_add=True)
    updated_at = models.DateTimeField("수정일", auto_now=True)

    class Meta:
        verbose_name = "파트너 로고"
        verbose_name_plural = "파트너 로고"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.name
