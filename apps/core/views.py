from django.shortcuts import render
from .models import SiteSettings, PartnerLogo


def home(request):
    """홈페이지"""
    try:
        site_settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        site_settings = None

    partners = PartnerLogo.objects.filter(is_active=True)

    context = {
        "site_settings": site_settings,
        "partners": partners,
    }

    return render(request, "core/home.html", context)
