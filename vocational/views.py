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


def vocational_job_sheet_view(request, filename: str):
    """Serve generated HTML job sheets safely from MEDIA_ROOT/vocational/resources."""
    if not JOB_SHEET_FILENAME_RE.fullmatch(filename):
        raise Http404("Invalid job sheet filename.")

    base_dir = (Path(settings.MEDIA_ROOT) / "vocational" / "resources").resolve()
    target_path = (base_dir / filename).resolve()

    if base_dir not in target_path.parents or not target_path.is_file():
        raise Http404("Job sheet file not found.")

    return FileResponse(
        open(target_path, "rb"),
        content_type="text/html; charset=utf-8",
    )


def _user_has_course_access(request, course: TradeCourse) -> bool:
    """
    Tier 1 (is_free_tier=True) is open to everyone.
    Tier 2 / Tier 3 require an active Enrollment OR staff/partner override.
    Session-based preview unlocks are still respected for previewing outline only.
    """
    if course.is_free_tier or course.tier == "tier_1":
        return True

    user = getattr(request, "user", None)
    if user and user.is_authenticated:
        if user.is_staff or user.is_superuser or getattr(user, "is_corporate_partner", False):
            return True

        from commerce.models import Enrollment
        active = Enrollment.objects.filter(
            user=user,
            trade_course=course,
            tier=course.tier,
            status="paid",
            revoked_at__isnull=True,
        ).first()
        if active and active.is_active:
            return True

    unlocked_slugs = request.session.get("unlocked_trade_courses", [])
    return course.slug in unlocked_slugs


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

    has_course_access = _user_has_course_access(request, course)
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