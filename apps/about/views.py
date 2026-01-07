from django.shortcuts import render
from .models import CompanyInfo, TeamMember, Milestone


def company(request):
    """회사 소개 페이지"""
    try:
        company_info = CompanyInfo.objects.first()
    except CompanyInfo.DoesNotExist:
        company_info = None

    team_members = TeamMember.objects.filter(is_active=True)
    milestones = Milestone.objects.all()

    context = {
        "company_info": company_info,
        "team_members": team_members,
        "milestones": milestones,
    }

    return render(request, "about/company.html", context)
