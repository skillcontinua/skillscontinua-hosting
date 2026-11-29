# File path: C:\hosting\skillscontinua_hosting\vocational\views.py
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import translation
from assessments.models import Certificate, Quiz, UserProgress
from .models import TradeCategory, TradeCourse, TradeLesson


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
    categories = TradeCategory.objects.prefetch_related(
        "trade_courses__modules__lessons",
        "trade_courses__quizzes",
    ).all()

    tracks = []
    for category in categories:
        cat_courses = list(category.trade_courses.all())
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
        "courses": TradeCourse.objects.select_related("category").all(),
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
                messages.info(
                    request,
                    f"Payment required to unlock {course.get_tier_display()}. "
                    f"Price: {price.price_amount} {price.currency}. "
                    "Checkout is coming soon — contact support to be enrolled.",
                )
            else:
                messages.warning(
                    request,
                    f"This {course.get_tier_display()} track is not yet priced. "
                    "Contact support to be enrolled.",
                )
            return redirect("vocational:course_detail", slug=course.slug)

        # Grant access (either via active enrollment or staff override).
        UserProgress.objects.get_or_create(
            user=request.user,
            trade_course=course,
            defaults={"is_active_student": True},
        )
        if staff_override and not active:
            messages.success(
                request,
                f"Staff access granted for {course.title}. Full track is unlocked.",
            )
        else:
            messages.success(
                request,
                f"Welcome to {course.title} ({course.get_tier_display()}). Full track is unlocked.",
            )
        return redirect("vocational:course_detail", slug=course.slug)

    # ------------------------------------------------------------------
    # GET: compute context for the page render
    # ------------------------------------------------------------------
    has_access = _user_has_course_access(request, course)
    sibling_courses = list(
        TradeCourse.objects.filter(category=course.category).order_by("tier", "title")
    )
    quizzes = Quiz.objects.filter(trade_course=course).order_by("tier", "id")

    # Feature 1: progress + certificate for the current user (if logged in)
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

    # Price lookup for the tier card on non-free tiers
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

    # [UPDATED] Feature 2: surface per-lesson checkpoint quizzes.
    lesson_quizzes = lesson.quizzes.filter(
        quiz_type__in=["formative", "module_test"]
    ).order_by("tier", "id")

    context = {
        "course": course,
        "lesson": lesson,
        "has_course_access": has_course_access,
        "can_view_lesson": can_view_lesson,
        "prev_lesson": prev_lesson,
        "next_lesson": next_lesson,
        "lesson_quizzes": lesson_quizzes,  # [UPDATED]
    }
    return render(request, "vocational/lesson_detail.html", context)