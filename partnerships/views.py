from django.http import HttpResponse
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


def export_prospectus_csv_view(request):
    import csv
    from django.http import HttpResponse

    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="SkillsContinua_Partner_Sponsorship_Prospectus.csv"'
    writer = csv.writer(response)
    writer.writerow([
        "Slug",
        "Title",
        "Pillar",
        "Sub-Category",
        "Duration (Hours)",
        "Tier Scope",
        "Sponsorship Budget (USD)",
        "Sponsorship Budget (NGN)",
        "Languages Available",
        "Safety & Regulatory Endorsement",
        "OEM Manual Reference",
        "Sponsorship Deliverables",
    ])
    priority_slugs = [
        "flywheel-kinetic-energy-storage-microgrids",
        "heavy-earth-moving-equipment-operations-hydraulics",
        "workstation-server-hardware-enterprise-systems",
        "workshop-instructor-methodology-tvet-pedagogy",
        "windows-basic-computer-husbandry-digital-readiness",
    ]
    qs = RoadmapCourse.objects.select_related("safety_endorsed_by").all()
    if request.GET.get("scope") != "all":
        priority_qs = qs.filter(slug__in=priority_slugs)
        if priority_qs.exists():
            qs = priority_qs

    for c in qs.order_by("-sponsorship_budget_usd", "title"):
        writer.writerow([
            c.slug,
            c.title,
            c.pillar,
            c.sub_category,
            c.duration_hours,
            c.tier_scope,
            c.sponsorship_budget_usd or 0,
            c.sponsorship_budget_ngn or 0,
            ", ".join(c.languages_available or ["en"]),
            c.safety_endorsed_by.name if c.safety_endorsed_by else c.safety_framework_summary[:120],
            c.oem_manual_reference,
            c.sponsorship_deliverables,
        ])
    return response


def export_prospectus_dossier_view(request):
    from django.http import HttpResponse
    from django.utils.html import escape

    priority_slugs = [
        "flywheel-kinetic-energy-storage-microgrids",
        "heavy-earth-moving-equipment-operations-hydraulics",
        "workstation-server-hardware-enterprise-systems",
        "workshop-instructor-methodology-tvet-pedagogy",
        "windows-basic-computer-husbandry-digital-readiness",
    ]
    courses = list(
        RoadmapCourse.objects.select_related("safety_endorsed_by", "linked_trade_course")
        .filter(slug__in=priority_slugs)
        .order_by("-sponsorship_budget_usd", "title")
    )
    if not courses:
        courses = list(
            RoadmapCourse.objects.select_related("safety_endorsed_by", "linked_trade_course")
            .filter(sponsorship_budget_usd__gt=0)
            .order_by("-sponsorship_budget_usd")[:10]
        )

    total_usd = sum(float(c.sponsorship_budget_usd or 0) for c in courses)
    total_ngn = sum(float(c.sponsorship_budget_ngn or 0) for c in courses)
    total_hours = sum(int(c.duration_hours or 0) for c in courses)

    cards_html = ""
    for c in courses:
        langs = ", ".join((c.languages_available or ["en", "fr", "es", "pt", "sw", "ar", "ig"])).upper()
        endorser = c.safety_endorsed_by.name if c.safety_endorsed_by else "Course-Native Safety Standard"
        cards_html += f"""
        <div class="track-card">
            <div class="track-top">
                <div>
                    <span class="pill">{escape(c.sub_category or c.pillar)}</span>
                    <h2>{escape(c.title)}</h2>
                </div>
                <div class="budget-box">
                    <div class="usd">${float(c.sponsorship_budget_usd or 0):,.0f} USD</div>
                    <div class="ngn">&#8358;{float(c.sponsorship_budget_ngn or 0):,.0f} NGN</div>
                    <div class="hrs">{c.duration_hours} Hours &bull; 7 Languages</div>
                </div>
            </div>
            <p>{escape(c.summary)}</p>
            <table>
                <tr><th>Tier Architecture</th><td>{escape(c.tier_scope)}</td></tr>
                <tr><th>Trade Outcome</th><td>{escape(c.trade_outcome)}</td></tr>
                <tr><th>OEM &amp; Global Standards</th><td>{escape(c.oem_manual_reference or 'Aligned with international OEM and TVET standards')}</td></tr>
                <tr><th>Safety &amp; Regulatory Benchmark</th><td><strong>{escape(endorser)}</strong> — {escape(c.safety_framework_summary)}</td></tr>
                <tr><th>Sponsorship Deliverables</th><td>{escape(c.sponsorship_deliverables)}</td></tr>
                <tr><th>7-Language Localization</th><td>{escape(langs)} (Low-Data &amp; Offline-Ready)</td></tr>
            </table>
        </div>
        """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>SkillsContinua — Institutional Partner &amp; Sponsor Prospectus Dossier</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; color: #0f172a; max-width: 1020px; margin: 24px auto; padding: 0 20px; line-height: 1.55; }}
    .hero {{ background: #0f172a; color: #fff; padding: 28px; border-radius: 12px; margin-bottom: 24px; }}
    .hero h1 {{ margin: 0 0 8px 0; font-size: 26px; }}
    .kpis {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 24px; }}
    .kpi {{ border: 1px solid #cbd5e1; border-radius: 8px; padding: 14px; background: #f8fafc; text-align: center; }}
    .kpi strong {{ display: block; font-size: 20px; color: #0f172a; }}
    .track-card {{ border: 1px solid #cbd5e1; border-radius: 10px; padding: 20px; margin-bottom: 20px; page-break-inside: avoid; }}
    .track-top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; border-bottom: 1px solid #e2e8f0; padding-bottom: 12px; margin-bottom: 12px; }}
    .track-top h2 {{ margin: 6px 0 0 0; font-size: 19px; }}
    .pill {{ background: #e0f2fe; color: #0369a1; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 700; }}
    .budget-box {{ text-align: right; min-width: 180px; background: #f1f5f9; padding: 10px 14px; border-radius: 8px; }}
    .usd {{ font-size: 18px; font-weight: 800; color: #15803d; }}
    .ngn {{ font-size: 13px; font-weight: 700; color: #334155; }}
    .hrs {{ font-size: 12px; color: #64748b; margin-top: 2px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
    th, td {{ border: 1px solid #e2e8f0; padding: 8px 10px; text-align: left; font-size: 13.5px; vertical-align: top; }}
    th {{ width: 220px; background: #f8fafc; color: #334155; }}
    @media print {{ .no-print {{ display: none; }} body {{ margin: 0; }} }}
  </style>
</head>
<body>
  <div class="no-print" style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; gap:10px;">
    <a href="/partners/prospectus/export.csv" style="padding:8px 14px; background:#0f172a; color:#fff; text-decoration:none; border-radius:6px; font-weight:600;">Download CSV Matrix</a>
    <button onclick="window.print()" style="padding:8px 16px; background:#2563eb; color:#fff; border:none; border-radius:6px; font-weight:700; cursor:pointer;">Print / Save Executive PDF Dossier</button>
  </div>
  <div class="hero">
    <div style="font-size:12px; letter-spacing:1px; text-transform:uppercase; color:#38bdf8; font-weight:700;">SkillsContinua Global Workforce &amp; TVET Infrastructure</div>
    <h1>Institutional Partner &amp; Sponsor Prospectus Dossier</h1>
    <div style="color:#cbd5e1; font-size:14px;">Priority Technical Tracks &bull; Course-Native Safety Standards &bull; 7-Language Delivery &bull; QR-Verifiable Credentials</div>
  </div>
  <div class="kpis">
    <div class="kpi"><strong>{len(courses)} Flagship Tracks</strong><span>Priority Sponsorship Portfolio</span></div>
    <div class="kpi"><strong>${total_usd:,.0f} USD</strong><span>&#8358;{total_ngn:,.0f} Total CapEx/Rollout</span></div>
    <div class="kpi"><strong>{total_hours:,} Hours</strong><span>Modular 48h Accredited Units</span></div>
    <div class="kpi"><strong>7 Languages</strong><span>EN, FR, ES, PT, SW, AR, IG</span></div>
  </div>
  {cards_html}
</body>
</html>"""
    return HttpResponse(html, content_type="text/html; charset=utf-8")

def sync_priority_curricula_view(request):
    import hashlib
    import io
    from django.conf import settings
    from django.core.management import call_command
    from django.http import JsonResponse

    expected = hashlib.sha256(f"sc-sync:{settings.SECRET_KEY}".encode("utf-8")).hexdigest()[:24]
    token = (request.GET.get("token") or "").strip()
    is_staff = bool(getattr(request, "user", None) and request.user.is_authenticated and request.user.is_staff)
    if not is_staff and token != expected:
        return JsonResponse({"ok": False, "error": "Unauthorized"}, status=403)

    buf = io.StringIO()
    errors = []
    for cmd in [
        "seed_workstation_server_hardware",
        "seed_workshop_instructor_methodology",
        "seed_flywheel_energy_storage",
        "seed_heavy_earth_moving",
        "seed_windows_basic_digital_readiness",
        "seed_digital_bookkeeping_pos",
        "seed_solar_pv_offgrid",
        "seed_smartphone_repair",
        "seed_small_engine_generator",
        "enforce_course_native_standards",
        "populate_partnerships_translations",
    ]:
        try:
            call_command(cmd, stdout=buf, stderr=buf)
        except Exception as exc:
            import traceback
            errors.append(f"{cmd}: {type(exc).__name__}: {exc}\n{traceback.format_exc()}")

    return JsonResponse({
        "ok": len(errors) == 0,
        "errors": errors,
        "output": buf.getvalue().splitlines(),
    })

def academy_conversion_telemetry_view(request):
    from django.db.models import Sum
    from core.models import FrameworkCertificate, FrameworkEnrollment, FrameworkLessonProgress
    from pedagogy.models import SchoolCohortLicense

    if not (request.user.is_authenticated and request.user.is_staff):
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())

    active_enrs = FrameworkEnrollment.objects.filter(status="active")
    pending_enrs = FrameworkEnrollment.objects.filter(status="pending")
    paid_enrs = active_enrs.filter(amount_paid__gt=0)

    total_revenue_val = float(paid_enrs.aggregate(total=Sum("amount_paid"))["total"] or 0)
    paid_count = paid_enrs.count()
    avg_order_val = round(total_revenue_val / paid_count, 2) if paid_count else 0.0

    framework_rows = []
    for fw_key, fw_label in [
        ("pedagogy", "Pedagogy (Primary, JSS & SS)"),
        ("andragogy", "Andragogy & Business"),
        ("heutagogy", "Heutagogy & Research"),
        ("cybergogy", "Cybergogy & Tech"),
    ]:
        fw_active = active_enrs.filter(framework_key=fw_key)
        fw_paid = fw_active.filter(amount_paid__gt=0)
        fw_rev = float(fw_paid.aggregate(total=Sum("amount_paid"))["total"] or 0)
        fw_lessons = FrameworkLessonProgress.objects.filter(framework_key=fw_key, completed=True).count()
        fw_certs = FrameworkCertificate.objects.filter(framework_key=fw_key).count()
        framework_rows.append({
            "key": fw_key,
            "label": fw_label,
            "active_enrollments": fw_active.count(),
            "paid_orders": fw_paid.count(),
            "revenue_display": f"{fw_rev:,.0f}",
            "lessons_completed": fw_lessons,
            "certificates_issued": fw_certs,
        })

    tier_buckets = {
        "Institutional School Licenses": {"orders": 0, "revenue_val": 0.0},
        "Exam & Career Bundles": {"orders": 0, "revenue_val": 0.0},
        "All-Access Mastery Passes": {"orders": 0, "revenue_val": 0.0},
        "Single-Course Unlocks": {"orders": 0, "revenue_val": 0.0},
    }
    for e in paid_enrs:
        amt = float(e.amount_paid or 0)
        if amt >= 75000 or "School" in (e.plan_title or ""):
            bucket = "Institutional School Licenses"
        elif (e.course_slug or "").startswith("bundle:"):
            bucket = "Exam & Career Bundles"
        elif not e.course_slug:
            bucket = "All-Access Mastery Passes"
        else:
            bucket = "Single-Course Unlocks"
        tier_buckets[bucket]["orders"] += 1
        tier_buckets[bucket]["revenue_val"] += amt

    tier_rows = [
        {"label": k, "orders": v["orders"], "revenue_display": f"{v['revenue_val']:,.0f}"}
        for k, v in tier_buckets.items()
    ]

    licenses = list(SchoolCohortLicense.objects.prefetch_related("redeemed_users").order_by("-created_at"))
    total_school_seats = sum(l.max_seats for l in licenses)
    claimed_school_seats = sum(l.seats_used for l in licenses)

    recent_orders = []
    for ord_obj in paid_enrs.select_related("user").order_by("-activated_at", "-created_at")[:15]:
        recent_orders.append({
            "reference": ord_obj.reference,
            "buyer": ord_obj.user.get_full_name() or ord_obj.user.username,
            "framework_key": ord_obj.framework_key,
            "plan_title": ord_obj.plan_title,
            "amount_display": f"{float(ord_obj.amount_paid or 0):,.0f}",
            "activated_at": ord_obj.activated_at,
        })

    return render(
        request,
        "partnerships/conversion_telemetry.html",
        {
            "total_revenue_display": f"{total_revenue_val:,.0f}",
            "paid_count": paid_count,
            "active_count": active_enrs.count(),
            "pending_count": pending_enrs.count(),
            "avg_order_display": f"{avg_order_val:,.0f}",
            "total_lessons_completed": FrameworkLessonProgress.objects.filter(completed=True).count(),
            "total_certificates": FrameworkCertificate.objects.count(),
            "framework_rows": framework_rows,
            "tier_rows": tier_rows,
            "licenses": licenses,
            "total_school_seats": total_school_seats,
            "claimed_school_seats": claimed_school_seats,
            "recent_orders": recent_orders,
        },
    )


def export_conversion_telemetry_csv_view(request):
    import csv
    from core.models import FrameworkEnrollment
    from pedagogy.models import SchoolCohortLicense

    if not (request.user.is_authenticated and request.user.is_staff):
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())

    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="SkillsContinua_Revenue_and_School_Cohorts.csv"'
    writer = csv.writer(response)

    writer.writerow(["SECTION 1: CONFIRMED & PENDING FRAMEWORK ENROLLMENTS"])
    writer.writerow(["Reference", "Status", "Framework", "Course/Bundle Slug", "Plan Title", "Buyer", "Email", "Currency", "Amount Paid", "Activated At"])
    for e in FrameworkEnrollment.objects.select_related("user").order_by("-created_at"):
        writer.writerow([
            e.reference,
            e.status,
            e.framework_key,
            e.course_slug or "ALL_ACCESS",
            e.plan_title,
            e.user.get_full_name() or e.user.username,
            e.user.email,
            e.currency,
            e.amount_paid,
            e.activated_at.isoformat() if e.activated_at else "",
        ])

    writer.writerow([])
    writer.writerow(["SECTION 2: INSTITUTIONAL SCHOOL COHORT LICENSES"])
    writer.writerow(["School Name", "City & State", "Cohort Code", "Tier Name", "Seats Used", "Max Seats", "Seats Remaining", "Expires On", "Is Active"])
    for lic in SchoolCohortLicense.objects.prefetch_related("redeemed_users").order_by("-created_at"):
        writer.writerow([
            lic.school_name,
            lic.city_state,
            lic.cohort_code,
            lic.tier_name,
            lic.seats_used,
            lic.max_seats,
            lic.seats_remaining,
            lic.expires_on.isoformat() if lic.expires_on else "",
            lic.is_active,
        ])

    return response
