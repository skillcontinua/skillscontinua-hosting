from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.core.paginator import Paginator
from django.db.models import Count, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from assessments.models import Certificate, CompetencyTranscript, UserProgress
from commerce.models import Enrollment
from vocational.models import TradeCourse

from .models import (
    DonorCohortVoucher,
    PartnerInquiry,
    PartnerOrganization,
    RoadmapCourse,
    SponsoredEquipmentSlot,
    TrainingHub,
)
from .templatetags.partnership_i18n import (
    SUPPORTED_PARTNER_LANGS,
    apply_lang_cookie,
    resolve_active_lang,
    translate_text,
)


def partners_hub_view(request):
    active_lang = resolve_active_lang(request)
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
            inquiry = PartnerInquiry.objects.create(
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
            ref_code = f"SC-INQ-{inquiry.id:04d}"
            target_label = inquiry.target_course.title if inquiry.target_course else "Multi-Track / Regional Program"
            try:
                send_mail(
                    subject=f"[SkillsContinua] Partnership Proposal Received ({ref_code})",
                    message=(
                        f"Hello {contact_name},\n\n"
                        f"Thank you for submitting an institutional partnership proposal for {org_name}.\n"
                        f"Reference ID: {ref_code}\n"
                        f"Contribution Model: {inquiry.get_contribution_model_display()}\n"
                        f"Target Track: {target_label}\n"
                        f"Budget / Scope: {budget_or_scope or 'To be scoped'}\n\n"
                        "Our global curriculum, safety, and training hub team will review your proposal and follow up shortly.\n\n"
                        "— SkillsContinua Global Partnerships Team"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[email],
                    fail_silently=True,
                )
                admin_recipient = getattr(settings, "PARTNERSHIP_ADMIN_EMAIL", settings.DEFAULT_FROM_EMAIL)
                admin_url = request.build_absolute_uri(
                    f"/admin/partnerships/partnerinquiry/{inquiry.id}/change/"
                )
                send_mail(
                    subject=f"[New Partner Proposal {ref_code}] {org_name} ({inquiry.get_partner_type_display()})",
                    message=(
                        f"Reference: {ref_code}\n"
                        f"Organization: {org_name}\n"
                        f"Contact: {contact_name} <{email}> | WhatsApp: {phone_whatsapp or 'N/A'}\n"
                        f"Partner Type: {inquiry.get_partner_type_display()}\n"
                        f"Model: {inquiry.get_contribution_model_display()}\n"
                        f"Target Course: {target_label}\n"
                        f"Budget/Scope: {budget_or_scope or 'N/A'}\n\n"
                        f"Message:\n{message_text}\n\n"
                        f"Review & Approve in Admin: {admin_url}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[admin_recipient],
                    fail_silently=True,
                )
            except Exception:
                pass

            messages.success(
                request,
                f"{translate_text('Thank you. Your international partnership proposal has been logged for our global curriculum and hub team.', active_lang)} ({ref_code})",
            )
            return redirect(f"{reverse('partnerships:hub')}?lang={active_lang}")
        messages.error(
            request,
            translate_text(
                "Please complete all required organization and contact fields.",
                active_lang,
            ),
        )

    pillar_summary = (
        RoadmapCourse.objects.values("pillar")
        .annotate(total=Count("id"), budget_usd=Sum("sponsorship_budget_usd"))
        .order_by("pillar")
    )

    context = {
        "active_lang": active_lang,
        "partner_langs": SUPPORTED_PARTNER_LANGS,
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
            "addressable_population": "3B+",
            "target_regions_count": 5,
            "total_target_courses": RoadmapCourse.objects.count() or 318,
            "languages_count": 7,
            "sponsored_seats": DonorCohortVoucher.objects.aggregate(
                total=Sum("seats_funded")
            )["total"]
            or 100,
            "certificates_issued": Certificate.objects.filter(is_revoked=False).count(),
            "transcripts_issued": CompetencyTranscript.objects.count(),
        },
    }
    response = render(request, "partnerships/hub.html", context)
    return apply_lang_cookie(response, active_lang)


def roadmap_catalog_view(request):
    active_lang = resolve_active_lang(request)
    qs = RoadmapCourse.objects.select_related(
        "lead_sponsor", "safety_endorsed_by", "linked_trade_course"
    )

    pillar = request.GET.get("pillar", "").strip()
    sub_category = request.GET.get("sub_category", "").strip()
    if pillar:
        qs = qs.filter(pillar=pillar)
    if sub_category:
        qs = qs.filter(sub_category__iexact=sub_category)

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

    if q:
        qs = qs.filter(
            Q(title__icontains=q)
            | Q(summary__icontains=q)
            | Q(trade_outcome__icontains=q)
            | Q(sub_category__icontains=q)
            | Q(search_synonyms__icontains=q)
        )

    items = list(qs)
    if language:
        items = [c for c in items if language in (c.languages_available or [])]
    if collection:
        items = [c for c in items if collection in (c.collection_tags or [])]

    paginator = Paginator(items, 12)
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
        "active_lang": active_lang,
        "partner_langs": SUPPORTED_PARTNER_LANGS,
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
            ("en", "English (Global / Africa / Asia / Oceania)"),
            ("fr", "Français (West & Central Africa / MENA)"),
            ("es", "Español (Latin America)"),
            ("pt", "Português (Brazil / Lusophone Africa)"),
            ("sw", "Kiswahili (East & Central Africa)"),
            ("ar", "العربية (Middle East & North Africa)"),
            ("ig", "Igbo (West Africa Hub)"),
        ],
    }
    response = render(request, "partnerships/roadmap.html", context)
    return apply_lang_cookie(response, active_lang)


def course_prospectus_view(request, slug):
    active_lang = resolve_active_lang(request)
    course = get_object_or_404(
        RoadmapCourse.objects.select_related(
            "lead_sponsor",
            "safety_endorsed_by",
            "linked_trade_course",
            "blueprint",
        ).prefetch_related("equipment_slots__sponsor_brand"),
        slug=slug,
    )
    context = {
        "active_lang": active_lang,
        "partner_langs": SUPPORTED_PARTNER_LANGS,
        "course": course,
        "blueprint": getattr(course, "blueprint", None),
        "equipment_slots": course.equipment_slots.all(),
    }
    response = render(request, "partnerships/course_prospectus.html", context)
    return apply_lang_cookie(response, active_lang)


@login_required
def redeem_voucher_view(request):
    active_lang = resolve_active_lang(request)
    trade_courses = TradeCourse.objects.all().order_by("title")
    if request.method == "POST":
        code = request.POST.get("voucher_code", "").strip().upper()
        trade_course_id = request.POST.get("trade_course_id")
        voucher = DonorCohortVoucher.objects.filter(code=code).first()
        trade_course = TradeCourse.objects.filter(id=trade_course_id).first()

        if not voucher or not voucher.can_redeem():
            messages.error(
                request,
                translate_text(
                    "Invalid, expired, or fully allocated donor voucher code.",
                    active_lang,
                ),
            )
        elif not trade_course:
            messages.error(
                request,
                translate_text(
                    "Please select a valid trade track to enroll in.",
                    active_lang,
                ),
            )
        else:
            enrollment, created = Enrollment.objects.get_or_create(
                user=request.user,
                trade_course=trade_course,
                tier=voucher.tier_unlocked,
                defaults={
                    "amount_paid": 0,
                    "currency": "USD",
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
                    f"{translate_text('Scholarship seat activated under', active_lang)} {voucher.cohort_name} ({voucher.funder.name})!",
                )
            else:
                messages.info(
                    request,
                    translate_text(
                        "You already have active access to this course tier.",
                        active_lang,
                    ),
                )
            return redirect("vocational:course_detail", slug=trade_course.slug)

    response = render(
        request,
        "partnerships/redeem_voucher.html",
        {
            "active_lang": active_lang,
            "partner_langs": SUPPORTED_PARTNER_LANGS,
            "trade_courses": trade_courses,
        },
    )
    return apply_lang_cookie(response, active_lang)

def partner_impact_telemetry_view(request, slug):
    active_lang = resolve_active_lang(request)
    org = get_object_or_404(PartnerOrganization, slug=slug)
    provided_token = (request.GET.get("token") or "").strip()

    is_authorized = bool(
        (request.user.is_authenticated and request.user.is_staff)
        or (provided_token and provided_token == str(org.impact_access_token))
    )
    if not is_authorized:
        return HttpResponseForbidden(
            "Valid partner telemetry access token required. Contact partnerships@skillscontinua.com for your organization's dashboard link."
        )

    vouchers = list(
        DonorCohortVoucher.objects.filter(funder=org).order_by("-created_at")
    )
    total_seats_funded = sum(v.seats_funded for v in vouchers)
    total_seats_used = sum(v.seats_used for v in vouchers)
    redemption_rate = (
        round((total_seats_used / total_seats_funded) * 100, 1)
        if total_seats_funded > 0
        else 0.0
    )

    sponsored_courses = list(
        RoadmapCourse.objects.filter(lead_sponsor=org).select_related("linked_trade_course")
    )
    endorsed_courses = list(
        RoadmapCourse.objects.filter(safety_endorsed_by=org).select_related("linked_trade_course")
    )
    equipment_slots = list(
        SponsoredEquipmentSlot.objects.filter(sponsor_brand=org).select_related("roadmap_course")
    )

    voucher_q = Q()
    for v in vouchers:
        voucher_q |= Q(payment_reference__startswith=f"GRANT-{v.code}-")

    linked_trade_ids = [
        c.linked_trade_course_id
        for c in (sponsored_courses + endorsed_courses)
        if c.linked_trade_course_id
    ]

    cohort_enrollments = Enrollment.objects.none()
    if vouchers or linked_trade_ids:
        combined_q = Q()
        if vouchers:
            combined_q |= voucher_q
        if linked_trade_ids:
            combined_q |= Q(trade_course_id__in=linked_trade_ids, status="paid")
        cohort_enrollments = (
            Enrollment.objects.filter(combined_q)
            .select_related("user", "trade_course")
            .distinct()
        )

    enrolled_user_ids = list(cohort_enrollments.values_list("user_id", flat=True).distinct())
    enrolled_course_ids = list(
        set(list(cohort_enrollments.values_list("trade_course_id", flat=True)) + linked_trade_ids)
    )

    progress_qs = UserProgress.objects.filter(
        user_id__in=enrolled_user_ids,
        trade_course_id__in=enrolled_course_ids,
    ) if (enrolled_user_ids and enrolled_course_ids) else UserProgress.objects.none()

    tier_1_completed_count = progress_qs.filter(tier_1_completed=True).count()
    tier_2_completed_count = progress_qs.filter(tier_2_completed=True).count()
    tier_3_completed_count = progress_qs.filter(tier_3_completed=True).count()

    certificates = list(
        Certificate.objects.filter(
            is_revoked=False,
            user_id__in=enrolled_user_ids,
            trade_course_id__in=enrolled_course_ids,
        )
        .select_related("user", "trade_course")
        .order_by("-issued_at")[:50]
    ) if (enrolled_user_ids and enrolled_course_ids) else []

    transcripts_count = (
        CompetencyTranscript.objects.filter(
            user_id__in=enrolled_user_ids,
            trade_course_id__in=enrolled_course_ids,
        ).count()
        if (enrolled_user_ids and enrolled_course_ids)
        else 0
    )

    avg_score = (
        round(sum(c.final_score for c in certificates) / len(certificates), 1)
        if certificates
        else 0.0
    )

    context = {
        "active_lang": active_lang,
        "partner_langs": SUPPORTED_PARTNER_LANGS,
        "org": org,
        "vouchers": vouchers,
        "sponsored_courses": sponsored_courses,
        "endorsed_courses": endorsed_courses,
        "equipment_slots": equipment_slots,
        "certificates": certificates,
        "telemetry": {
            "total_seats_funded": total_seats_funded,
            "total_seats_used": total_seats_used,
            "redemption_rate": redemption_rate,
            "active_learners": len(enrolled_user_ids),
            "tier_1_completed": tier_1_completed_count,
            "tier_2_completed": tier_2_completed_count,
            "tier_3_completed": tier_3_completed_count,
            "certificates_issued": len(certificates),
            "transcripts_issued": transcripts_count,
            "avg_score": avg_score,
            "equipment_slots_count": len(equipment_slots),
        },
    }
    response = render(request, "partnerships/impact_telemetry.html", context)
    return apply_lang_cookie(response, active_lang)
