# File path: C:\hosting\skillscontinua_hosting\vocational\views.py
from pathlib import Path
import re

from django.conf import settings
from django.contrib import messages
from django.db.models import Q
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import translation

from assessments.models import Certificate, Quiz, UserProgress
from .models import TradeCategory, TradeCourse, TradeGlossaryTerm, TradeLesson

JOB_SHEET_FILENAME_RE = re.compile(r"^[A-Za-z0-9_-]+\.html$")


def vocational_job_sheet_view(request, filename):
    """Serve or dynamically generate printable vocational job-sheet HTML resources (zero 404/500)."""
    import os
    import re
    from django.conf import settings
    from django.http import Http404, HttpResponse
    from django.utils.html import escape
    from .models import TradeLesson

    safe_name = os.path.basename(filename)
    if not safe_name.endswith(".html"):
        raise Http404("Invalid job sheet resource.")

    target_dir = os.path.join(settings.MEDIA_ROOT, "vocational", "resources")
    target_path = os.path.join(target_dir, safe_name)
    if os.path.isfile(target_path):
        with open(target_path, "r", encoding="utf-8") as fh:
            return HttpResponse(fh.read(), content_type="text/html; charset=utf-8")

    m = re.search(r"-lesson-(\d+)-job-sheet\.html$", safe_name)
    if not m:
        raise Http404("Requested job sheet was not found.")

    lesson_id = int(m.group(1))
    lesson = (
        TradeLesson.objects.select_related("module__trade_course__category")
        .filter(id=lesson_id)
        .first()
    )
    if not lesson:
        raise Http404("Requested lesson job sheet was not found.")

    course = lesson.module.trade_course
    raw_lines = [ln.strip() for ln in (lesson.step_by_step_field_guide or "").splitlines() if ln.strip()][:12]
    steps_html = "".join(
        f"<tr><td><input type='checkbox'></td><td><strong>Step {idx}</strong></td><td>{escape(line)}</td><td>________</td></tr>"
        for idx, line in enumerate(raw_lines, start=1)
    )
    if not steps_html:
        steps_html = (
            "<tr><td><input type='checkbox'></td><td><strong>Step 1</strong></td>"
            "<td>Verify safety lockout, baseline readings, and tool calibration before execution.</td>"
            "<td>________</td></tr>"
        )

    tier_display = course.get_tier_display() if hasattr(course, "get_tier_display") else str(course.tier)
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Job Sheet — {escape(lesson.title)} | SkillsContinua</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; color: #0f172a; max-width: 900px; margin: 24px auto; padding: 0 20px; line-height: 1.5; }}
    .header {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 3px solid #0f172a; padding-bottom: 12px; margin-bottom: 20px; }}
    .badge {{ background: #0f172a; color: #fff; padding: 4px 10px; border-radius: 4px; font-size: 12px; font-weight: 700; }}
    .box {{ border: 1px solid #cbd5e1; border-radius: 8px; padding: 14px; margin-bottom: 16px; background: #f8fafc; }}
    .safety {{ border-left: 5px solid #dc2626; background: #fef2f2; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 8px; }}
    th, td {{ border: 1px solid #cbd5e1; padding: 8px 10px; text-align: left; font-size: 14px; }}
    th {{ background: #0f172a; color: #fff; }}
    @media print {{ .no-print {{ display: none; }} body {{ margin: 0; }} }}
  </style>
</head>
<body>
  <div class="no-print" style="text-align:right; margin-bottom:12px;">
    <button onclick="window.print()" style="padding:8px 16px; background:#2563eb; color:#fff; border:none; border-radius:6px; font-weight:700; cursor:pointer;">Print / Save as PDF Job Sheet</button>
  </div>
  <div class="header">
    <div>
      <span class="badge">{escape(course.category.name)} &bull; {escape(tier_display)}</span>
      <h1 style="margin:8px 0 4px 0; font-size:22px;">FIELD JOB SHEET &amp; QC CHECKLIST</h1>
      <div style="color:#475569; font-size:14px;"><strong>Course:</strong> {escape(course.title)} &nbsp;|&nbsp; <strong>Lesson:</strong> {escape(lesson.title)}</div>
    </div>
    <div style="text-align:right; font-size:13px;">
      <strong>SkillsContinua Standard</strong><br>Job ID: SC-JS-{lesson.id}<br>Est. Duration: {lesson.estimated_minutes} mins
    </div>
  </div>
  <div class="box">
    <strong>Required Tools &amp; PPE:</strong><br>{escape(course.required_tools or "Standard Trade PPE & Calibrated Diagnostic Toolkit")}
  </div>
  <div class="box safety">
    <strong style="color:#991b1b;">Mandatory Safety &amp; Lockout Protocol:</strong><br>{escape(lesson.safety_and_traps or course.safety_guidelines or "Follow standard lockout/tagout and ESD safety protocols.")}
  </div>
  <h2 style="font-size:16px; margin-bottom:6px;">Field Execution &amp; Verification Sign-Off Table</h2>
  <table>
    <thead>
      <tr><th style="width:40px;">Done</th><th style="width:90px;">Stage</th><th>Action &amp; Tolerance Standard</th><th style="width:110px;">Reading / Init.</th></tr>
    </thead>
    <tbody>{steps_html}</tbody>
  </table>
  <div class="box" style="margin-top:18px; display:flex; justify-content:space-between; gap:20px;">
    <div><strong>Technician Name:</strong> ___________________________</div>
    <div><strong>Supervisor / Client Sign-Off:</strong> ___________________________</div>
    <div><strong>Date:</strong> _______________</div>
  </div>
</body>
</html>"""

    try:
        os.makedirs(target_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as fh:
            fh.write(html_doc)
    except OSError:
        pass

    return HttpResponse(html_doc, content_type="text/html; charset=utf-8")

def _user_has_tier_access(request, course: TradeCourse, required_tier: str = "tier_1") -> bool:
    """
    Tier 1 is free for everyone.
    Tier 2 requires a paid tier_2 or tier_3 Enrollment.
    Tier 3 requires a paid tier_3 Enrollment.
    """
    if required_tier == "tier_1":
        return True

    user = getattr(request, "user", None)
    if user and user.is_authenticated:
        if user.is_staff or user.is_superuser or getattr(user, "is_corporate_partner", False):
            return True

        from commerce.models import Enrollment
        allowed_tiers = ["tier_2", "tier_3"] if required_tier == "tier_2" else ["tier_3"]
        qs = Enrollment.objects.filter(
            user=user,
            trade_course=course,
            tier__in=allowed_tiers,
            status="paid",
            revoked_at__isnull=True,
        )
        if any(e.is_active for e in qs):
            return True

    unlocked_slugs = request.session.get("unlocked_trade_courses", [])
    return course.slug in unlocked_slugs


def _user_has_course_access(request, course: TradeCourse) -> bool:
    return _user_has_tier_access(request, course, course.tier or "tier_1")


def _sync_user_language(request):
    """Sync active language with authenticated user's preferred_language if no session override exists."""
    user = getattr(request, "user", None)
    if (
        user
        and user.is_authenticated
        and not request.session.get("_language")
        and getattr(user, "preferred_language", None)
    ):
        translation.activate(user.preferred_language)
        request.LANGUAGE_CODE = user.preferred_language


def course_list_view(request):
    _sync_user_language(request)
    selected_category = request.GET.get("category", "").strip()
    selected_tier = request.GET.get("tier", "").strip()
    search_query = request.GET.get("q", "").strip()

    all_categories = list(TradeCategory.objects.all())
    categories = all_categories
    if selected_category:
        categories = [c for c in categories if c.slug == selected_category]

    courses_qs = TradeCourse.objects.select_related("category").only(
        "id", "slug", "title", "tier", "is_free_tier", "duration_hours",
        "description", "credential_awarded", "banner_image", "category_id",
        "category__id", "category__name", "category__slug", "category__description", "category__logo_image",
    )
    if selected_category:
        courses_qs = courses_qs.filter(category__slug=selected_category)
    if selected_tier in {"tier_1", "tier_2", "tier_3"}:
        courses_qs = courses_qs.filter(tier=selected_tier)
    if search_query:
        courses_qs = courses_qs.filter(
            Q(title__icontains=search_query) | Q(description__icontains=search_query)
        )

    from django.core.paginator import Paginator
    from django.db.models import Count

    all_categories = list(
        TradeCategory.objects.annotate(course_total=Count("trade_courses")).order_by("name")
    )

    all_courses = list(courses_qs.order_by("category__name", "tier", "title"))
    paginator = Paginator(all_courses, 24)
    page_obj = paginator.get_page(request.GET.get("page", 1))

    courses_by_cat = {}
    for c in page_obj.object_list:
        courses_by_cat.setdefault(c.category_id, []).append(c)

    tracks = []
    for category in categories:
        cat_courses = courses_by_cat.get(category.id, [])
        if not cat_courses:
            continue
        tier_map = {c.tier: c for c in cat_courses}
        tracks.append(
            {
                "category": category,
                "tier_1": tier_map.get("tier_1"),
                "tier_2": tier_map.get("tier_2"),
                "tier_3": tier_map.get("tier_3"),
                "courses": cat_courses,
            }
        )

    context = {
        "tracks": tracks,
        "courses": page_obj.object_list,
        "page_obj": page_obj,
        "total_matching_courses": paginator.count,
        "all_categories": all_categories,
        "selected_category": selected_category,
        "selected_tier": selected_tier,
        "search_query": search_query,
    }
    return render(request, "vocational/course_list.html", context)


def course_detail_view(request, slug):
    _sync_user_language(request)
    course = get_object_or_404(
        TradeCourse.objects.select_related("category").prefetch_related(
            "modules__lessons",
            "glossary_terms",
            "quizzes",
        ),
        slug=slug,
    )

    # ------------------------------------------------------------------
    # POST: unlock_tier handler
    # ------------------------------------------------------------------
    if request.method == "POST" and request.POST.get("action") == "unlock_tier":
        if not request.user.is_authenticated:
            messages.info(
                request,
                "Sign in or create a free learner account first to enroll in Tier 2 and Tier 3 tracks.",
            )
            return redirect("vocational:course_detail", slug=course.slug)

        # Tier 1 is free — enrollment is immediate, no payment.
        if course.is_free_tier or course.tier == "tier_1":
            UserProgress.objects.get_or_create(
                user=request.user,
                trade_course=course,
                defaults={"is_active_student": True},
            )
            messages.success(
                request,
                f"Tier 1 access activated for {course.title}. Start learning now.",
            )
            return redirect("vocational:course_detail", slug=course.slug)

        # Tier 2 / Tier 3: require an active Enrollment, OR staff/partner override.
        from commerce.models import Enrollment, PriceTier

        user = request.user
        staff_override = (
            user.is_staff
            or user.is_superuser
            or getattr(user, "is_corporate_partner", False)
        )

        active_enrollment = Enrollment.objects.filter(
            user=user,
            trade_course=course,
            tier=course.tier,
            status="paid",
            revoked_at__isnull=True,
        ).first()
        active = bool(active_enrollment and active_enrollment.is_active)

        if not active and not staff_override:
            price = PriceTier.objects.filter(
                trade_course=course, tier=course.tier, is_active=True
            ).first()
            if price and price.price_amount and price.price_amount > 0:
                return redirect("commerce:checkout", course_slug=course.slug)
            else:
                messages.warning(
                    request,
                    f"This {course.get_tier_display()} track is not yet priced. "
                    "Contact support to be enrolled.",
                )
            return redirect("vocational:course_detail", slug=course.slug)

    # ------------------------------------------------------------------
    # GET: compute context for the page render
    # ------------------------------------------------------------------
    has_access = _user_has_course_access(request, course)
    base_prefix = course.title.split("—")[0].split(" - Tier")[0].strip()
    raw_siblings = list(
        TradeCourse.objects.filter(
            category=course.category,
            title__startswith=base_prefix,
        ).order_by("tier", "title")
    )
    # Only show the 3-Tier Switcher when the track actually has distinct Tier 1 / Tier 2 / Tier 3 courses
    distinct_tiers = {s.tier for s in raw_siblings}
    sibling_courses = raw_siblings if len(distinct_tiers) > 1 and len(raw_siblings) <= 6 else []
    quizzes = Quiz.objects.filter(trade_course=course).order_by("tier", "id")

    progress = None
    certificate = None
    if request.user.is_authenticated:
        progress = UserProgress.objects.filter(
            user=request.user, trade_course=course
        ).first()
        certificate = (
            Certificate.objects.filter(
                user=request.user, trade_course=course, is_revoked=False
            )
            .order_by("-issued_at")
            .first()
        )

    price_tier = None
    if not (course.is_free_tier or course.tier == "tier_1"):
        from commerce.models import PriceTier
        price_tier = PriceTier.objects.filter(
            trade_course=course, tier=course.tier, is_active=True
        ).first()

    context = {
        "course": course,
        "has_access": has_access,
        "sibling_courses": sibling_courses,
        "quizzes": quizzes,
        "progress": progress,
        "certificate": certificate,
        "price_tier": price_tier,
    }
    return render(request, "vocational/course_detail.html", context)


def lesson_detail_view(request, course_slug, lesson_id):
    _sync_user_language(request)
    course = get_object_or_404(TradeCourse.objects.select_related("category"), slug=course_slug)
    lesson = get_object_or_404(
        TradeLesson.objects.select_related("module"),
        id=lesson_id,
        module__trade_course=course,
    )

    required_tier = getattr(lesson.module, "tier", None) or course.tier or "tier_1"
    has_course_access = _user_has_tier_access(request, course, required_tier)
    can_view_lesson = has_course_access or lesson.is_free_preview

    course_lessons = list(
        TradeLesson.objects.filter(module__trade_course=course).order_by(
            "module__order", "order", "id"
        )
    )
    prev_lesson = None
    next_lesson = None
    for idx, item in enumerate(course_lessons):
        if item.id == lesson.id:
            if idx > 0:
                prev_lesson = course_lessons[idx - 1]
            if idx + 1 < len(course_lessons):
                next_lesson = course_lessons[idx + 1]
            break

    lesson_quizzes = lesson.quizzes.filter(
        quiz_type__in=["formative", "module_test"]
    ).order_by("tier", "id")

    glossary_qs = TradeGlossaryTerm.objects.filter(
        Q(course=course) | Q(course__isnull=True, category=course.category)
    )
    if course.tier == "tier_1" and not has_course_access:
        glossary_qs = glossary_qs.filter(available_from_tier_1=True)
    glossary_terms = glossary_qs.order_by("order", "term")

    context = {
        "course": course,
        "lesson": lesson,
        "has_course_access": has_course_access,
        "can_view_lesson": can_view_lesson,
        "prev_lesson": prev_lesson,
        "next_lesson": next_lesson,
        "lesson_quizzes": lesson_quizzes,
        "glossary_terms": glossary_terms,
    }
    return render(request, "vocational/lesson_detail.html", context)


def career_pathway_view(request):
    """Interactive Self-Employment & Career Pathway Matcher (offline-capable)."""
    return render(request, "vocational/career_pathway.html", {
        "page_title": "Self-Employment & Career Pathway Matcher | SkillsContinua",
    })


def hub_dashboard_view(request):
    """Instructor & Village Hub Offline Readiness, Cohort Rubric & Sync Dashboard."""
    from .models import TradeCourse, TradeCategory
    categories = TradeCategory.objects.all().order_by('name')
    featured_courses = TradeCourse.objects.select_related('category').filter(
        slug__in=[
            'windows-basic-digital-readiness-t1',
            'windows-computer-husbandry-software-t2',
            'windows-malware-defense-digital-mastery-t3',
            'off-grid-solar-tier-1-foundation',
            'workstation-server-hardware-tier-1-foundation',
            'cctv-intercom-network-tier-1-foundation',
            'smartphone-repair-tier-1-foundation',
            'flywheel-energy-storage-basics-t1',
            'heavy-earth-moving-foundation-t1',
            'digital-bookkeeping-pos-t1',
            'solar-pv-offgrid-t1',
            'smartphone-hardware-repair-t1',
            'small-engine-generator-t1',
        ]
    ).order_by('title')
    return render(request, 'vocational/hub_dashboard.html', {
        'page_title': 'Instructor & Village Hub Readiness Dashboard | SkillsContinua',
        'categories': categories,
        'featured_courses': featured_courses,
        'total_courses': TradeCourse.objects.count(),
    })
