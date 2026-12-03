import hashlib
import hmac
import json
import os
import urllib.request
import uuid
from io import BytesIO

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import translation as dj_translation
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import (
    ArticulationCertificate,
    ArticulationCourse,
    ArticulationEnrollment,
    ArticulationLesson,
    ArticulationLessonProgress,
    ArticulationPricingPlan,
)


def user_unlocked_course_ids(user):
    """Return set of ArticulationCourse IDs unlocked for this user (or 'ALL' if All-Access Pass)."""
    if not user or not user.is_authenticated:
        return set()
    if user.is_staff or user.is_superuser:
        return "ALL"
    active = ArticulationEnrollment.objects.filter(user=user, status="active").select_related("plan")
    unlocked = set()
    for enr in active:
        if enr.plan.scope == "all_access":
            return "ALL"
        if enr.course_id:
            unlocked.add(enr.course_id)
        elif enr.plan.course_id:
            unlocked.add(enr.plan.course_id)
    return unlocked


def home(request):
    courses = list(ArticulationCourse.objects.prefetch_related("modules__lessons").order_by("id"))
    featured_course = next((c for c in courses if c.is_featured), None) or (courses[0] if courses else None)
    unlocked_ids = user_unlocked_course_ids(request.user)
    plans = ArticulationPricingPlan.objects.filter(is_active=True)

    completed_ids = set()
    certificates = []
    if request.user.is_authenticated:
        completed_ids = set(
            ArticulationLessonProgress.objects.filter(user=request.user, completed=True).values_list("lesson_id", flat=True)
        )
        certificates = list(ArticulationCertificate.objects.filter(user=request.user))

    for idx, c in enumerate(courses, start=1):
        c.card_number = idx
        c.has_full_access = (
            c.is_free_tier
            or unlocked_ids == "ALL"
            or (isinstance(unlocked_ids, set) and c.id in unlocked_ids)
        )
        c_lessons = [l for m in c.modules.all() for l in m.lessons.all()]
        c.total_lessons_count = len(c_lessons)
        c.completed_lessons_count = sum(1 for l in c_lessons if l.id in completed_ids)

    return render(
        request,
        "articulation/home.html",
        {
            "courses": courses,
            "featured_course": featured_course,
            "plans": plans,
            "completed_count": len(completed_ids),
            "certificates": certificates,
        },
    )


def course_detail(request, slug):
    course = get_object_or_404(
        ArticulationCourse.objects.prefetch_related("modules__lessons"),
        slug=slug,
    )
    unlocked_ids = user_unlocked_course_ids(request.user)
    has_course_access = (
        course.is_free_tier
        or unlocked_ids == "ALL"
        or (isinstance(unlocked_ids, set) and course.id in unlocked_ids)
    )
    completed_ids = set()
    certificate = None
    if request.user.is_authenticated:
        completed_ids = set(
            ArticulationLessonProgress.objects.filter(
                user=request.user, lesson__module__course=course, completed=True
            ).values_list("lesson_id", flat=True)
        )
        certificate = ArticulationCertificate.objects.filter(user=request.user, course=course).first()

    matching_plan = (
        ArticulationPricingPlan.objects.filter(is_active=True, course=course).first()
        or ArticulationPricingPlan.objects.filter(is_active=True, scope="all_access").first()
    )
    all_access_plan = ArticulationPricingPlan.objects.filter(is_active=True, scope="all_access").first()

    return render(
        request,
        "articulation/course_detail.html",
        {
            "course": course,
            "modules": course.modules.all(),
            "has_course_access": has_course_access,
            "completed_ids": completed_ids,
            "certificate": certificate,
            "matching_plan": matching_plan,
            "all_access_plan": all_access_plan,
        },
    )


def lesson_detail(request, slug, lesson_id):
    course = get_object_or_404(ArticulationCourse, slug=slug)
    lesson = get_object_or_404(
        ArticulationLesson.objects.select_related("module__course"),
        pk=lesson_id,
        module__course=course,
    )
    all_lessons = list(
        ArticulationLesson.objects.filter(module__course=course).order_by(
            "module__order", "order", "id"
        )
    )
    idx = all_lessons.index(lesson)
    prev_lesson = all_lessons[idx - 1] if idx > 0 else None
    next_lesson = all_lessons[idx + 1] if idx < len(all_lessons) - 1 else None

    unlocked_ids = user_unlocked_course_ids(request.user)
    has_course_access = (
        course.is_free_tier
        or unlocked_ids == "ALL"
        or (isinstance(unlocked_ids, set) and course.id in unlocked_ids)
    )
    is_unlocked = lesson.is_free_preview or has_course_access

    is_completed = False
    if request.user.is_authenticated:
        is_completed = ArticulationLessonProgress.objects.filter(
            user=request.user, lesson=lesson, completed=True
        ).exists()

    matching_plan = (
        ArticulationPricingPlan.objects.filter(is_active=True, course=course).first()
        or ArticulationPricingPlan.objects.filter(is_active=True, scope="all_access").first()
    )
    all_access_plan = ArticulationPricingPlan.objects.filter(is_active=True, scope="all_access").first()

    return render(
        request,
        "articulation/lesson_detail.html",
        {
            "course": course,
            "lesson": lesson,
            "prev_lesson": prev_lesson,
            "next_lesson": next_lesson,
            "is_unlocked": is_unlocked,
            "has_course_access": has_course_access,
            "is_completed": is_completed,
            "matching_plan": matching_plan,
            "all_access_plan": all_access_plan,
        },
    )


def pricing(request):
    plans = ArticulationPricingPlan.objects.filter(is_active=True).select_related("course")
    unlocked_ids = user_unlocked_course_ids(request.user)
    return render(
        request,
        "articulation/pricing.html",
        {
            "plans": plans,
            "unlocked_ids": unlocked_ids,
        },
    )


@login_required
def checkout_plan(request, plan_slug):
    plan = get_object_or_404(ArticulationPricingPlan, slug=plan_slug, is_active=True)

    # Free tier activates immediately
    if plan.price_ngn == 0 and float(plan.price_usd) == 0:
        ref = f"FREE-{request.user.id}-{plan.slug}-{uuid.uuid4().hex[:6].upper()}"
        enr = ArticulationEnrollment.objects.create(
            user=request.user,
            plan=plan,
            course=plan.course,
            gateway="free",
            currency="NGN",
            amount_paid=0,
            reference=ref,
        )
        enr.activate()
        messages.success(request, f"Activated: {plan.name}")
        if plan.course:
            return redirect("articulation:course_detail", slug=plan.course.slug)
        return redirect("articulation:home")

    gateway = (request.POST.get("gateway") or request.GET.get("gateway") or "paystack").lower()
    reference = f"SC-ART-{request.user.id}-{uuid.uuid4().hex[:10].upper()}"
    callback_url = request.build_absolute_uri(reverse("articulation:payment_verify")) + f"?reference={reference}"

    if gateway == "stripe":
        stripe_secret = os.environ.get("STRIPE_SECRET_KEY", "").strip()
        enr = ArticulationEnrollment.objects.create(
            user=request.user,
            plan=plan,
            course=plan.course,
            gateway="stripe",
            currency="USD",
            amount_paid=plan.price_usd,
            reference=reference,
        )
        if not stripe_secret:
            messages.info(
                request,
                "Stripe checkout key is not configured yet in environment variables (STRIPE_SECRET_KEY). "
                "Set STRIPE_SECRET_KEY on Render to enable live international card payments.",
            )
            return redirect("articulation:pricing")

        try:
            import stripe
            stripe.api_key = stripe_secret
            session = stripe.checkout.Session.create(
                mode="payment",
                customer_email=request.user.email or None,
                line_items=[
                    {
                        "price_data": {
                            "currency": "usd",
                            "unit_amount": int(float(plan.price_usd) * 100),
                            "product_data": {
                                "name": plan.name,
                                "description": plan.tagline,
                            },
                        },
                        "quantity": 1,
                    }
                ],
                metadata={"reference": reference, "user_id": str(request.user.id), "plan_slug": plan.slug},
                success_url=callback_url + "&session_id={CHECKOUT_SESSION_ID}",
                cancel_url=request.build_absolute_uri(reverse("articulation:pricing")),
            )
            return redirect(session.url)
        except Exception as exc:
            messages.error(request, f"Stripe initialization error: {exc}")
            return redirect("articulation:pricing")

    # Default: Paystack (NGN Bank Transfer, USSD, Mobile Money, Local & International Cards)
    paystack_secret = os.environ.get("PAYSTACK_SECRET_KEY", "").strip()
    enr = ArticulationEnrollment.objects.create(
        user=request.user,
        plan=plan,
        course=plan.course,
        gateway="paystack",
        currency="NGN",
        amount_paid=plan.price_ngn,
        reference=reference,
    )
    if not paystack_secret:
        messages.info(
            request,
            "Paystack secret key is not configured yet in environment variables (PAYSTACK_SECRET_KEY). "
            "Set PAYSTACK_SECRET_KEY on Render to enable instant NGN bank transfer, USSD & card payments.",
        )
        return redirect("articulation:pricing")

    try:
        payload = json.dumps(
            {
                "email": request.user.email or f"{request.user.username}@skillscontinua.com",
                "amount": int(plan.price_ngn) * 100,
                "reference": reference,
                "callback_url": callback_url,
                "metadata": {"user_id": request.user.id, "plan_slug": plan.slug},
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            "https://api.paystack.co/transaction/initialize",
            data=payload,
            headers={
                "Authorization": f"Bearer {paystack_secret}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if data.get("status") and data.get("data", {}).get("authorization_url"):
            return redirect(data["data"]["authorization_url"])
        messages.error(request, "Unable to start Paystack checkout. Please try again.")
    except Exception as exc:
        messages.error(request, f"Paystack connection error: {exc}")
    return redirect("articulation:pricing")


def payment_verify(request):
    reference = (request.GET.get("reference") or request.GET.get("trxref") or "").strip()
    if not reference:
        return redirect("articulation:pricing")
    enr = get_object_or_404(ArticulationEnrollment, reference=reference)

    if enr.status == "active":
        messages.success(request, f"Access active: {enr.plan.name}")
        return redirect("articulation:home")

    if enr.gateway == "paystack":
        secret = os.environ.get("PAYSTACK_SECRET_KEY", "").strip()
        if secret:
            req = urllib.request.Request(
                f"https://api.paystack.co/transaction/verify/{reference}",
                headers={"Authorization": f"Bearer {secret}"},
            )
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if data.get("status") and data.get("data", {}).get("status") == "success":
                enr.activate()
                messages.success(request, f"Payment confirmed! {enr.plan.name} is now unlocked.")
                return redirect("articulation:home")

    elif enr.gateway == "stripe":
        secret = os.environ.get("STRIPE_SECRET_KEY", "").strip()
        session_id = request.GET.get("session_id", "").strip()
        if secret and session_id:
            import stripe
            stripe.api_key = secret
            session = stripe.checkout.Session.retrieve(session_id)
            if session.payment_status == "paid":
                enr.activate()
                messages.success(request, f"Payment confirmed! {enr.plan.name} is now unlocked.")
                return redirect("articulation:home")

    messages.warning(request, "Payment verification is still pending. Refresh shortly or contact support.")
    return redirect("articulation:pricing")


@csrf_exempt
@require_POST
def paystack_webhook(request):
    secret = os.environ.get("PAYSTACK_SECRET_KEY", "").strip()
    sig = request.headers.get("x-paystack-signature", "")
    if secret:
        expected = hmac.new(secret.encode("utf-8"), request.body, hashlib.sha512).hexdigest()
        if not hmac.compare_digest(expected, sig):
            return HttpResponse(status=401)
    try:
        event = json.loads(request.body.decode("utf-8"))
        if event.get("event") == "charge.success":
            ref = event.get("data", {}).get("reference", "")
            enr = ArticulationEnrollment.objects.filter(reference=ref).first()
            if enr:
                enr.activate()
    except Exception:
        pass
    return HttpResponse(status=200)


@login_required
@require_POST
def mark_lesson_complete(request, slug, lesson_id):
    course = get_object_or_404(ArticulationCourse, slug=slug)
    lesson = get_object_or_404(ArticulationLesson, pk=lesson_id, module__course=course)
    rating = max(1, min(5, int(request.POST.get("self_rating", 5) or 5)))

    ArticulationLessonProgress.objects.update_or_create(
        user=request.user,
        lesson=lesson,
        defaults={"completed": True, "self_rating": rating},
    )

    # Check if learner completed all 9 lessons of this Card (and has access / credential eligibility)
    course_lessons = ArticulationLesson.objects.filter(module__course=course)
    completed_course_lessons = ArticulationLessonProgress.objects.filter(
        user=request.user, lesson__in=course_lessons, completed=True
    ).count()

    unlocked_ids = user_unlocked_course_ids(request.user)
    has_access = (
        course.is_free_tier
        or unlocked_ids == "ALL"
        or (isinstance(unlocked_ids, set) and course.id in unlocked_ids)
    )

    if has_access and completed_course_lessons >= course_lessons.count() and course_lessons.count() > 0:
        cert, created = ArticulationCertificate.objects.get_or_create(
            user=request.user,
            course=course,
            defaults={"credential_title": course.credential_awarded or f"{course.title} — Mastery Credential"},
        )
        if created:
            messages.success(
                request,
                f"Congratulations! You completed {course.title} and earned verified credential {cert.certificate_code}!",
            )

    # Check if learner completed ALL 36 lessons across all 4 Cards
    total_lessons = ArticulationLesson.objects.count()
    total_completed = ArticulationLessonProgress.objects.filter(user=request.user, completed=True).count()
    if unlocked_ids == "ALL" and total_lessons > 0 and total_completed >= total_lessons:
        ArticulationCertificate.objects.get_or_create(
            user=request.user,
            course=None,
            defaults={"credential_title": "Skillscontinua Master Credential in Articulation & Executive Communication (36 Lessons)"},
        )

    return redirect("articulation:lesson_detail", slug=course.slug, lesson_id=lesson.id)


def verify_certificate(request, certificate_code):
    cert = ArticulationCertificate.objects.select_related("user", "course").filter(
        certificate_code__iexact=certificate_code.strip()
    ).first()
    return render(
        request,
        "articulation/verify_certificate.html",
        {
            "certificate": cert,
            "queried_code": certificate_code.strip(),
        },
    )


def lesson_audio_stream(request, pk):
    lesson = get_object_or_404(ArticulationLesson, pk=pk)
    lang = (request.GET.get("lang") or dj_translation.get_language() or "en").split("-")[0].lower()
    with dj_translation.override(lang):
        lesson_loc = ArticulationLesson.objects.get(pk=lesson.pk)
        narration = (
            f"{lesson_loc.title}. "
            f"{lesson_loc.why_it_matters} "
            f"{lesson_loc.core_explanation} "
            f"{lesson_loc.speaking_exercise}"
        ).strip()

    gtts_lang_map = {
        "en": "en",
        "fr": "fr",
        "es": "es",
        "pt": "pt",
        "sw": "sw",
        "ar": "ar",
        "ig": "ig",
    }
    target_tts = gtts_lang_map.get(lang, "en")

    try:
        from gtts import gTTS
        buf = BytesIO()
        try:
            tts = gTTS(text=narration[:2800], lang=target_tts, slow=False)
            tts.write_to_fp(buf)
        except ValueError:
            tts = gTTS(text=narration[:2800], lang="sw" if lang == "ig" else "en", slow=False)
            tts.write_to_fp(buf)
        buf.seek(0)
        resp = HttpResponse(buf.read(), content_type="audio/mpeg")
        resp["Cache-Control"] = "public, max-age=86400"
        return resp
    except Exception as exc:
        return JsonResponse({"error": str(exc)}, status=503)
