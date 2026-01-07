from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ConsultationRequest


def consultation(request):
    """상담 신청 페이지"""
    if request.method == "POST":
        # 폼 데이터 처리
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        interest_area = request.POST.get("interest_area")
        region = request.POST.get("region")
        message = request.POST.get("message")

        # 상담 신청 저장
        consultation_request = ConsultationRequest.objects.create(
            name=name,
            phone=phone,
            email=email,
            interest_area=interest_area,
            region=region,
            message=message,
        )

        messages.success(request, "상담 신청이 완료되었습니다. 빠른 시일 내에 연락드리겠습니다.")
        return redirect("core:home")

    return render(request, "contacts/consultation.html")
