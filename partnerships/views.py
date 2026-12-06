# C:\hosting\skillscontinua_hosting\partnerships\views.py
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from assessments.models import Certificate, CompetencyTranscript
from commerce.models import Enrollment
from vocational.models import TradeCourse

from .models import (
    DonorCohortVoucher,
    PartnerInquiry,
    PartnerOrganization,
    RoadmapCourse,
    TrainingHub,
)


def partners_hub_view(request):
    selected_course_slug = request.GET.get("sponsor_course", "").strip()
    selected_course = None
    if selected_course_slug:
        selected_course = RoadmapCourse.objects.filter(slug=selected_course_slug).first()

    if request.method == "POST":
        org_name = request.POST.get("organization_name", "").strip()
        contact_name = request.POST.get("contact_name", "").strip()
        email = request.POST.get("email", "").strip()
        phone_whatsapp = request.POST.get("phone_whatsapp", "").strip()
        partner_type = request.POST.get("partner_type", "oem")
        contribution_model = request.POST.get("contribution_model", "course_sponsorship")
        target_course_id = request.POST.get("target_course") or None
        budget_or_scope = request.POST.get("budget_or_scope", "").strip()
        message_text = request.POST.get("message", "").strip()

        if org_name and contact_name and email and message_text:
            PartnerInquiry.objects.create(
                organization_name=org_name,
                contact_name=contact_name,
                email=email,
                phone_whatsapp=phone_whatsapp,
                partner_type=partner_type,
                contribution_model=contribution_model,
                target_course_id=target_course_id,
                budget_or_scope=budget_or_scope,
                message=message_text,
            )
            messages.success(
                request,
                "Thank you. Your partnership inquiry has been logged for our curriculum & hub team.",
            )
            return redirect("partnerships:hub")
        messages.error(request, "Please complete all required organization and contact fields.")

    pillar_summary = (
        RoadmapCourse.objects.values("pillar")
        .annotate(total=Count("id"), budget_ngn=Sum("sponsorship_budget_ngn"))
        .order_by("pillar")
    )

    context = {
        "partners": PartnerOrganization.objects.filter(is_verified_active=True)[:12],
        "training_hubs": TrainingHub.objects.filter(is_active=True),
        "priority_courses": RoadmapCourse.objects.filter(
            development_status__in=["live", "priority_build"]
        )[:8],
        "seeking_sponsor_courses": RoadmapCourse.objects.filter(
            development_status="seeking_sponsor"
        )[:8],
        "all_roadmap_courses": RoadmapCourse.objects.all(),
        "selected_course": selected_course,
        "pillar_summary": pillar_summary,
        "metrics": {
            "total_target_courses": 318,
            "cataloged_tracks": RoadmapCourse.objects.count(),
            "live_trade_courses": TradeCourse.objects.count(),
            "languages_count": 7,
            "pilot_target_learners": 100,
            "certificates_issued": Certificate.objects.filter(is_revoked=False).count(),
            "transcripts_issued": CompetencyTranscript.objects.count(),
            "sponsored_seats": DonorCohortVoucher.objects.aggregate(
                total=Sum("seats_funded")
            )["total"]
            or 100,
        },
    }
    return render(request, "partnerships/hub.html", context)


def roadmap_catalog_view(request):
    qs = RoadmapCourse.objects.select_related("lead_sponsor", "safety_endorsed_by", "linked_trade_course")

    # 1. Pillar & Sub-category hierarchy
    pillar = request.GET.get("pillar", "").strip()
    sub_category = request.GET.get("sub_category", "").strip()
    if pillar:
        qs = qs.filter(pillar=pillar)
    if sub_category:
        qs = qs.filter(sub_category__iexact=sub_category)

    # 2. Decision filters (Language pinned first)
    language = request.GET.get("lang_filter", "").strip()
    status = request.GET.get("status", "").strip()
    tool_cost = request.GET.get("tool_cost", "").strip()
    pricing = request.GET.get("pricing", "").strip()
    low_data = request.GET.get("low_data", "").strip()
    collection = request.GET.get("collection", "").strip()
    q = request.GET.get("q", "").strip()

    if status:
        qs = qs.filter(development_status=status)
    if tool_cost:
        qs = qs.filter(startup_tool_cost=tool_cost)
    if pricing == "free":
        qs = qs.filter(is_free_tier=True)
    elif pricing == "paid":
        qs = qs.filter(is_free_tier=False)
    if low_data == "1":
        qs = qs.filter(is_low_data_friendly=True)

    # 3. Search across title, summary, trade outcome, sub-category & local synonyms
    if q:
        qs = qs.filter(
            Q(title__icontains=q)
            | Q(summary__icontains=q)
            | Q(trade_outcome__icontains=q)
            | Q(sub_category__icontains=q)
            | Q(search_synonyms__icontains=q)
        )

    # JSON list filters (SQLite-safe Python filtering for language & featured collections)
    items = list(qs)
    if language:
        items = [c for c in items if language in (c.languages_available or [])]
    if collection:
        items = [c for c in items if collection in (c.collection_tags or [])]

    paginator = Paginator(items, 12)  # 12 courses per page for low-bandwidth browsing
    page_obj = paginator.get_page(request.GET.get("page"))

    pillar_counts = {
        row["pillar"]: row["count"]
        for row in RoadmapCourse.objects.values("pillar").annotate(count=Count("id"))
    }
    sub_categories = (
        RoadmapCourse.objects.values("pillar", "sub_category")
        .annotate(count=Count("id"))
        .order_by("pillar", "sub_category")
    )

    context = {
        "page_obj": page_obj,
        "total_filtered": len(items),
        "pillar_choices": RoadmapCourse.PILLAR_CHOICES,
        "pillar_counts": pillar_counts,
        "sub_categories": sub_categories,
        "selected": {
            "pillar": pillar,
            "sub_category": sub_category,
            "lang_filter": language,
            "status": status,
            "tool_cost": tool_cost,
            "pricing": pricing,
            "low_data": low_data,
            "collection": collection,
            "q": q,
        },
        "language_options": [
            ("en", "English"),
            ("fr", "Français (French)"),
            ("es", "Español (Spanish)"),
            ("pt", "Português (Portuguese)"),
            ("sw", "Kiswahili (Swahili)"),
            ("ar", "العربية (Arabic)"),
            ("ig", "Igbo"),
        ],
    }
    return render(request, "partnerships/roadmap.html", context)


def course_prospectus_view(request, slug):
    course = get_object_or_404(
        RoadmapCourse.objects.select_related(
            "lead_sponsor", "safety_endorsed_by", "linked_trade_course"
        ).prefetch_related("equipment_slots__sponsor_brand"),
        slug=slug,
    )
    context = {
        "course": course,
        "equipment_slots": course.equipment_slots.all(),
    }
    return render(request, "partnerships/course_prospectus.html", context)


@login_required
def redeem_voucher_view(request):
    trade_courses = TradeCourse.objects.all().order_by("title")
    if request.method == "POST":
        code = request.POST.get("voucher_code", "").strip().upper()
        trade_course_id = request.POST.get("trade_course_id")
        voucher = DonorCohortVoucher.objects.filter(code=code).first()
        trade_course = TradeCourse.objects.filter(id=trade_course_id).first()

        if not voucher or not voucher.can_redeem():
            messages.error(request, "Invalid, expired, or fully allocated donor voucher code.")
        elif not trade_course:
            messages.error(request, "Please select a valid trade track to enroll in.")
        else:
            enrollment, created = Enrollment.objects.get_or_create(
                user=request.user,
                trade_course=trade_course,
                tier=voucher.tier_unlocked,
                defaults={
                    "amount_paid": 0,
                    "currency": "NGN",
                    "payment_reference": f"GRANT-{voucher.code}-{request.user.id}",
                    "payment_gateway": "donor_voucher",
                    "status": "active",
                    "granted_at": timezone.now(),
                },
            )
            if created:
                voucher.seats_used += 1
                voucher.save(update_fields=["seats_used"])
                messages.success(
                    request,
                    f"Scholarship seat activated under {voucher.cohort_name} ({voucher.funder.name})!",
                )
            else:
                messages.info(request, "You already have active access to this course tier.")
            return redirect("vocational:course_detail", slug=trade_course.slug)

    return render(
        request,
        "partnerships/redeem_voucher.html",
        {"trade_courses": trade_courses},
    )