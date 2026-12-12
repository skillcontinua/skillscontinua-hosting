import json
import os
import urllib.request
import uuid
from io import BytesIO

from django.apps import apps
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import translation as dj_translation
from django.views.decorators.http import require_POST

from core.models import FrameworkCertificate, FrameworkEnrollment, FrameworkLessonProgress

FRAMEWORK_META = {
    "pedagogy": {
        "name": "Pedagogy",
        "headline": "Structured Foundational Teaching & Learner Scaffolding",
        "subtitle": "Master curriculum sequencing, guided practice, visual scaffolding, and formative mastery checks across 7 languages.",
        "badge_class": "bg-info text-dark",
        "course_model": ("pedagogy", "PedagogicCourse"),
        "module_model": ("pedagogy", "PedagogicModule"),
        "lesson_model": ("pedagogy", "PedagogicLesson"),
        "extra_lesson_field": "interactive_activity_hint",
        "extra_lesson_label": "Interactive Classroom & Guided Activity",
        "all_access_ngn": 18500,
        "all_access_usd": "22.00",
        "single_ngn": 6500,
        "single_usd": "8.00",
    },
    "andragogy": {
        "name": "Andragogy & Business",
        "headline": "Self-Directed Adult Mastery, Venture Execution & Practical ROI",
        "subtitle": "Built for working adults and entrepreneurs: problem-centered business execution, local market strategy, and measurable income skills.",
        "badge_class": "bg-warning text-dark",
        "course_model": ("andragogy", "AndragogicCourse"),
        "module_model": ("andragogy", "AndragogicModule"),
        "lesson_model": ("andragogy", "AndragogicLesson"),
        "extra_lesson_field": "local_market_application",
        "extra_lesson_label": "Local Market & Venture Application",
        "all_access_ngn": 22500,
        "all_access_usd": "27.00",
        "single_ngn": 7500,
        "single_usd": "9.00",
    },
    "heutagogy": {
        "name": "Heutagogy",
        "headline": "Self-Determined Capability, Research Synthesis & Innovation",
        "subtitle": "Go beyond competency to true capability: double-loop reflection, autonomous inquiry, and real-world capstone innovation.",
        "badge_class": "bg-danger text-white",
        "course_model": ("heutagogy", "HeutagogicCourse"),
        "module_model": ("heutagogy", "HeutagogicModule"),
        "lesson_model": ("heutagogy", "HeutagogicLesson"),
        "extra_lesson_field": "self_directed_research_prompt",
        "extra_lesson_label": "Self-Directed Inquiry & Capstone Prompt",
        "all_access_ngn": 24500,
        "all_access_usd": "29.00",
        "single_ngn": 8500,
        "single_usd": "10.00",
    },
    "cybergogy": {
        "name": "Cybergogy & Tech",
        "headline": "Digital-First Engineering, AI Workflows & Cloud Execution",
        "subtitle": "Hands-on digital pedagogy: modern software stacks, prompt/code sandboxes, and globally verifiable technical credentials.",
        "badge_class": "bg-success text-white",
        "course_model": ("cybergogy", "CybergogicCourse"),
        "module_model": ("cybergogy", "CybergogicModule"),
        "lesson_model": ("cybergogy", "CybergogicLesson"),
        "extra_lesson_field": "code_or_prompt_sandbox",
        "extra_lesson_label": "Code & Prompt Engineering Sandbox",
        "all_access_ngn": 24500,
        "all_access_usd": "29.00",
        "single_ngn": 8500,
        "single_usd": "10.00",
    },
}


def _get_models(framework_key):
    meta = FRAMEWORK_META[framework_key]
    Course = apps.get_model(*meta["course_model"])
    Module = apps.get_model(*meta["module_model"])
    Lesson = apps.get_model(*meta["lesson_model"])
    return meta, Course, Module, Lesson


def _unlocked_slugs(user, framework_key):
    if not user or not user.is_authenticated:
        return set()
    if user.is_staff or user.is_superuser:
        return "ALL"
    enrs = FrameworkEnrollment.objects.filter(user=user, framework_key=framework_key, status="active")
    unlocked = set()
    for e in enrs:
        if not e.course_slug:
            return "ALL"
        unlocked.add(e.course_slug)
    return unlocked


def _get_paystack_secret():
    return (getattr(settings, "PAYSTACK_SECRET_KEY", "") or os.environ.get("PAYSTACK_SECRET_KEY", "")).strip()


def framework_home(request, framework_key):
    meta, Course, Module, Lesson = _get_models(framework_key)
    courses = list(Course.objects.prefetch_related("modules__lessons").order_by("id"))
    unlocked = _unlocked_slugs(request.user, framework_key)

    completed_ids = set()
    certificates = []
    if request.user.is_authenticated:
        completed_ids = set(
            FrameworkLessonProgress.objects.filter(
                user=request.user, framework_key=framework_key, completed=True
            ).values_list("lesson_id", flat=True)
        )
        certificates = list(FrameworkCertificate.objects.filter(user=request.user, framework_key=framework_key))

    for idx, c in enumerate(courses, start=1):
        c.card_number = idx
        c.has_full_access = c.is_free_tier or unlocked == "ALL" or (isinstance(unlocked, set) and c.slug in unlocked)
        c_lessons = [l for m in c.modules.all() for l in m.lessons.all()]
        c.total_lessons_count = len(c_lessons)
        c.completed_lessons_count = sum(1 for l in c_lessons if l.id in completed_ids)

    return render(
        request,
        "academy/home.html",
        {
            "fw_key": framework_key,
            "meta": meta,
            "courses": courses,
            "completed_count": len(completed_ids),
            "certificates": certificates,
        },
    )


def framework_pricing(request, framework_key):
    meta, Course, Module, Lesson = _get_models(framework_key)
    courses = list(Course.objects.order_by("id"))
    plans = []
    for idx, c in enumerate(courses, start=1):
        if c.is_free_tier:
            plans.append({
                "slug": f"free-{c.slug}",
                "course_slug": c.slug,
                "name": f"Card {idx} — {c.title}",
                "tagline": c.description[:140],
                "price_ngn": 0,
                "price_usd": "0.00",
                "is_popular": False,
                "bullets": [
                    f"Full free access to {c.title}",
                    "Native MP3 audio narration across all 7 languages",
                    "Downloadable Foundation study notes",
                    "Free Lesson 1 previews across all advanced cards",
                ],
            })
        else:
            plans.append({
                "slug": f"card-{c.slug}",
                "course_slug": c.slug,
                "name": f"Card {idx} — {c.title}",
                "tagline": c.description[:140],
                "price_ngn": meta["single_ngn"],
                "price_usd": meta["single_usd"],
                "is_popular": False,
                "bullets": [
                    f"Unlocks every lesson & practical drill in {c.title}",
                    "7-language MP3 audio studio streaming",
                    "Interactive checkpoint assessments",
                    f"Verifiable PDF/QR Certificate: {c.credential_awarded or c.title}",
                ],
            })

    plans.append({
        "slug": f"all-access-{framework_key}",
        "course_slug": "",
        "name": f"Complete {meta['name']} Mastery Pass (All Cards + PDF/QR Credential)",
        "tagline": f"Lifetime access to every card, module, audio studio, and verified PDF certificate in {meta['name']}.",
        "price_ngn": meta["all_access_ngn"],
        "price_usd": meta["all_access_usd"],
        "is_popular": True,
        "bullets": [
            f"Unlocks ALL Cards & Lessons in {meta['name']} (Save 45%)",
            "Full 7-language native MP3 audio streaming",
            "Interactive practical checkpoints & capability tracking",
            f"Official Verifiable PDF Certificate in {meta['name']} Mastery",
        ],
    })

    return render(
        request,
        "academy/pricing.html",
        {
            "fw_key": framework_key,
            "meta": meta,
            "plans": plans,
        },
    )


@login_required
def framework_checkout(request, framework_key, plan_slug):
    meta, Course, Module, Lesson = _get_models(framework_key)
    course_slug = ""
    amount_ngn = meta["all_access_ngn"]
    plan_title = f"Complete {meta['name']} Mastery Pass"

    if plan_slug.startswith("free-"):
        c_slug = plan_slug[5:]
        c = get_object_or_404(Course, slug=c_slug)
        ref = f"FREE-FW-{request.user.id}-{uuid.uuid4().hex[:8].upper()}"
        enr = FrameworkEnrollment.objects.create(
            user=request.user,
            framework_key=framework_key,
            course_slug=c.slug,
            plan_title=c.title,
            gateway="free",
            currency="NGN",
            amount_paid=0,
            reference=ref,
        )
        enr.activate()
        messages.success(request, f"Activated: {c.title}")
        return redirect(f"{framework_key}:course_detail", slug=c.slug)

    if plan_slug.startswith("card-"):
        c_slug = plan_slug[5:]
        c = get_object_or_404(Course, slug=c_slug)
        course_slug = c.slug
        amount_ngn = meta["single_ngn"]
        plan_title = c.title

    reference = f"SC-FW-{request.user.id}-{uuid.uuid4().hex[:10].upper()}"
    callback_url = request.build_absolute_uri(reverse(f"{framework_key}:payment_verify")) + f"?reference={reference}"

    FrameworkEnrollment.objects.create(
        user=request.user,
        framework_key=framework_key,
        course_slug=course_slug,
        plan_title=plan_title,
        gateway="paystack",
        currency="NGN",
        amount_paid=amount_ngn,
        reference=reference,
    )

    paystack_secret = _get_paystack_secret()
    if not paystack_secret:
        messages.info(request, "Paystack secret key is not configured on this server yet.")
        return redirect(f"{framework_key}:pricing")

    try:
        payload = json.dumps(
            {
                "email": request.user.email or f"{request.user.username}@skillscontinua.com",
                "amount": int(amount_ngn) * 100,
                "reference": reference,
                "callback_url": callback_url,
                "metadata": {"user_id": request.user.id, "framework_key": framework_key, "plan_slug": plan_slug},
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            "https://api.paystack.co/transaction/initialize",
            data=payload,
            headers={
                "Authorization": f"Bearer {paystack_secret}",
                "Content-Type": "application/json",
                "User-Agent": "Skillscontinua/1.0 (+https://skillscontinua-hosting-1.onrender.com)",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if data.get("status") and data.get("data", {}).get("authorization_url"):
            return redirect(data["data"]["authorization_url"])
    except Exception as exc:
        messages.error(request, f"Paystack connection error: {exc}")
    return redirect(f"{framework_key}:pricing")


def framework_payment_verify(request, framework_key):
    reference = (request.GET.get("reference") or request.GET.get("trxref") or "").strip()
    if not reference:
        return redirect(f"{framework_key}:pricing")
    enr = get_object_or_404(FrameworkEnrollment, reference=reference)
    if enr.status == "active":
        messages.success(request, f"Access active: {enr.plan_title}")
        return redirect(f"{framework_key}:home")

    secret = _get_paystack_secret()
    if secret:
        req = urllib.request.Request(
            f"https://api.paystack.co/transaction/verify/{reference}",
            headers={
                "Authorization": f"Bearer {secret}",
                "User-Agent": "Skillscontinua/1.0 (+https://skillscontinua-hosting-1.onrender.com)",
            },
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if data.get("status") and data.get("data", {}).get("status") == "success":
            enr.activate()
            messages.success(request, f"Payment confirmed! {enr.plan_title} is now unlocked.")
            return redirect(f"{framework_key}:home")

    messages.warning(request, "Payment verification is still pending. Refresh shortly.")
    return redirect(f"{framework_key}:pricing")


def framework_course_detail(request, framework_key, slug):
    meta, Course, Module, Lesson = _get_models(framework_key)
    course = get_object_or_404(Course.objects.prefetch_related("modules__lessons"), slug=slug)
    unlocked = _unlocked_slugs(request.user, framework_key)
    has_course_access = course.is_free_tier or unlocked == "ALL" or (isinstance(unlocked, set) and course.slug in unlocked)

    completed_ids = set()
    certificate = None
    if request.user.is_authenticated:
        completed_ids = set(
            FrameworkLessonProgress.objects.filter(
                user=request.user, framework_key=framework_key, completed=True
            ).values_list("lesson_id", flat=True)
        )
        certificate = FrameworkCertificate.objects.filter(
            user=request.user, framework_key=framework_key, course_slug=course.slug
        ).first()

    return render(
        request,
        "academy/course_detail.html",
        {
            "fw_key": framework_key,
            "meta": meta,
            "course": course,
            "modules": course.modules.all(),
            "has_course_access": has_course_access,
            "completed_ids": completed_ids,
            "certificate": certificate,
        },
    )



def _resolve_course_lesson(Lesson, course, lesson_id):
    all_lessons = list(Lesson.objects.select_related("module__course").filter(module__course=course).order_by("module__order", "order", "id"))
    for idx, item in enumerate(all_lessons):
        if item.pk == lesson_id:
            return item, all_lessons, idx
    if 1 <= lesson_id <= len(all_lessons):
        idx = lesson_id - 1
        return all_lessons[idx], all_lessons, idx
    from django.http import Http404
    raise Http404("Lesson not found in this course.")

def framework_lesson_detail(request, framework_key, slug, lesson_id):
    meta, Course, Module, Lesson = _get_models(framework_key)
    course = get_object_or_404(Course, slug=slug)
    lesson, all_lessons, idx = _resolve_course_lesson(Lesson, course, lesson_id)
    prev_lesson = all_lessons[idx - 1] if idx > 0 else None
    next_lesson = all_lessons[idx + 1] if idx < len(all_lessons) - 1 else None

    unlocked = _unlocked_slugs(request.user, framework_key)
    has_course_access = course.is_free_tier or unlocked == "ALL" or (isinstance(unlocked, set) and course.slug in unlocked)
    is_unlocked = lesson.is_free_preview or has_course_access

    is_completed = False
    if request.user.is_authenticated:
        is_completed = FrameworkLessonProgress.objects.filter(
            user=request.user, framework_key=framework_key, lesson_id=lesson.id, completed=True
        ).exists()

    extra_field_val = getattr(lesson, meta["extra_lesson_field"], "")

    return render(
        request,
        "academy/lesson_detail.html",
        {
            "fw_key": framework_key,
            "meta": meta,
            "course": course,
            "lesson": lesson,
            "prev_lesson": prev_lesson,
            "next_lesson": next_lesson,
            "is_unlocked": is_unlocked,
            "has_course_access": has_course_access,
            "is_completed": is_completed,
            "extra_field_val": extra_field_val,
        },
    )


@login_required
@require_POST
def framework_mark_complete(request, framework_key, slug, lesson_id):
    meta, Course, Module, Lesson = _get_models(framework_key)
    course = get_object_or_404(Course, slug=slug)
    lesson, _, _ = _resolve_course_lesson(Lesson, course, lesson_id)
    rating = max(1, min(5, int(request.POST.get("self_rating", 5) or 5)))

    FrameworkLessonProgress.objects.update_or_create(
        user=request.user,
        framework_key=framework_key,
        lesson_id=lesson.id,
        defaults={"completed": True, "self_rating": rating},
    )

    course_lesson_ids = list(Lesson.objects.filter(module__course=course).values_list("id", flat=True))
    completed_count = FrameworkLessonProgress.objects.filter(
        user=request.user, framework_key=framework_key, lesson_id__in=course_lesson_ids, completed=True
    ).count()

    unlocked = _unlocked_slugs(request.user, framework_key)
    has_access = course.is_free_tier or unlocked == "ALL" or (isinstance(unlocked, set) and course.slug in unlocked)

    if has_access and course_lesson_ids and completed_count >= len(course_lesson_ids):
        cert, created = FrameworkCertificate.objects.get_or_create(
            user=request.user,
            framework_key=framework_key,
            course_slug=course.slug,
            defaults={"credential_title": course.credential_awarded or f"{course.title} — Mastery Credential"},
        )
        if created:
            messages.success(request, f"Congratulations! You earned verified credential {cert.certificate_code}!")

    return redirect(f"{framework_key}:lesson_detail", slug=course.slug, lesson_id=lesson.id)


def framework_free_notes(request, framework_key, slug, lesson_id):
    meta, Course, Module, Lesson = _get_models(framework_key)
    course = get_object_or_404(Course, slug=slug)
    lesson, _, _ = _resolve_course_lesson(Lesson, course, lesson_id)
    if not (course.is_free_tier or lesson.is_free_preview):
        messages.warning(request, "Downloadable study notes are reserved for Foundation Free lessons.")
        return redirect(f"{framework_key}:lesson_detail", slug=course.slug, lesson_id=lesson.id)

    lang = (request.GET.get("lang") or dj_translation.get_language() or "en").split("-")[0].lower()
    with dj_translation.override(lang):
        loc_course = Course.objects.get(pk=course.pk)
        loc_lesson = Lesson.objects.get(pk=lesson.pk)
        content = (
            f"SKILLSCONTINUA ACADEMY — {meta['name'].upper()} STUDY NOTES ({lang.upper()})\n"
            f"Course: {loc_course.title}\n"
            f"Lesson: {loc_lesson.title}\n"
            f"{'=' * 64}\n\n"
            f"LEARNING OBJECTIVES:\n{loc_lesson.learning_objectives}\n\n"
            f"WHY IT MATTERS:\n{loc_lesson.why_it_matters}\n\n"
            f"CORE EXPLANATION:\n{loc_lesson.core_explanation}\n\n"
            f"STEP-BY-STEP GUIDE:\n{loc_lesson.step_by_step_guide}\n\n"
            f"PRACTICE ACTIVITY:\n{loc_lesson.practice_activity}\n"
        )
    resp = HttpResponse(content, content_type="text/plain; charset=utf-8")
    resp["Content-Disposition"] = f'attachment; filename="Skillscontinua-{framework_key}-L{loc_lesson.id}-{lang}.txt"'
    return resp


def framework_audio_stream(request, framework_key, pk):
    meta, Course, Module, Lesson = _get_models(framework_key)
    lesson = get_object_or_404(Lesson, pk=pk)
    lang = (request.GET.get("lang") or dj_translation.get_language() or "en").split("-")[0].lower()
    with dj_translation.override(lang):
        loc = Lesson.objects.get(pk=lesson.pk)
        narration = f"{loc.title}. {loc.why_it_matters} {loc.core_explanation} {loc.practice_activity}".strip()

    try:
        from gtts import gTTS
        buf = BytesIO()
        try:
            tts = gTTS(text=narration[:2800], lang=lang, slow=False)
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


def framework_verify_certificate(request, framework_key, certificate_code):
    meta, Course, Module, Lesson = _get_models(framework_key)
    cert = FrameworkCertificate.objects.select_related("user").filter(
        certificate_code__iexact=certificate_code.strip()
    ).first()
    return render(
        request,
        "academy/verify_certificate.html",
        {
            "fw_key": framework_key,
            "meta": meta,
            "certificate": cert,
            "queried_code": certificate_code.strip(),
        },
    )


def framework_certificate_pdf(request, framework_key, certificate_code):
    meta, Course, Module, Lesson = _get_models(framework_key)
    cert = get_object_or_404(
        FrameworkCertificate.objects.select_related("user"),
        certificate_code__iexact=certificate_code.strip(),
    )
    lang = (request.GET.get("lang") or dj_translation.get_language() or "en").split("-")[0].lower()
    learner_name = cert.user.get_full_name() or cert.user.username
    verify_url = request.build_absolute_uri(reverse(f"{framework_key}:verify_certificate", args=[cert.certificate_code]))

    try:
        from reportlab.lib.pagesizes import landscape, A4
        from reportlab.pdfgen import canvas

        buf = BytesIO()
        c = canvas.Canvas(buf, pagesize=landscape(A4))
        w, h = landscape(A4)
        c.setStrokeColorRGB(0.08, 0.25, 0.45)
        c.setLineWidth(4)
        c.rect(28, 28, w - 56, h - 56)
        c.setFont("Helvetica-Bold", 14)
        c.drawCentredString(w / 2, h - 90, f"SKILLSCONTINUA ACADEMY — {meta['name'].upper()}")
        c.setFont("Helvetica-Bold", 24)
        c.drawCentredString(w / 2, h - 135, "CERTIFICATE OF MASTERY")
        c.setFont("Helvetica-Bold", 26)
        c.drawCentredString(w / 2, h - 220, learner_name)
        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(w / 2, h - 295, cert.credential_title[:90])
        c.setFont("Helvetica", 11)
        c.drawCentredString(w / 2, h - 365, f"Credential ID: {cert.certificate_code}   |   Issued: {cert.issued_at.strftime('%Y-%m-%d')}")
        c.setFont("Helvetica", 9)
        c.drawCentredString(w / 2, h - 395, f"Verify Online: {verify_url}")
        c.showPage()
        c.save()
        buf.seek(0)
        resp = HttpResponse(buf.read(), content_type="application/pdf")
        resp["Content-Disposition"] = f'attachment; filename="{cert.certificate_code}-{lang}.pdf"'
        return resp
    except Exception:
        txt = f"SKILLSCONTINUA ACADEMY\n{learner_name}\n{cert.credential_title}\nID: {cert.certificate_code}\nVerify: {verify_url}\n"
        resp = HttpResponse(txt, content_type="text/plain; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="{cert.certificate_code}-{lang}.txt"'
        return resp


@login_required
@require_POST
def redeem_school_cohort_code(request, framework_key="pedagogy"):
    from pedagogy.models import SchoolCohortLicense

    raw_code = (request.POST.get("cohort_code") or "").strip().upper()
    next_url = request.POST.get("next") or reverse(f"{framework_key}:home")

    if not raw_code:
        messages.error(request, "Please enter a valid School Cohort Access Code.")
        return redirect(next_url)

    license_obj = SchoolCohortLicense.objects.filter(cohort_code__iexact=raw_code).first()
    if not license_obj or not license_obj.is_valid_now():
        messages.error(request, "Invalid or expired School Cohort Access Code. Please verify with your School Principal or Bursar.")
        return redirect(next_url)

    already_member = license_obj.redeemed_users.filter(pk=request.user.pk).exists()
    if not already_member and license_obj.seats_remaining <= 0:
        messages.error(request, f"All {license_obj.max_seats} student/staff seats on {license_obj.school_name}'s cohort license have been claimed.")
        return redirect(next_url)

    if not already_member:
        license_obj.redeemed_users.add(request.user)

    enr, created = FrameworkEnrollment.objects.get_or_create(
        user=request.user,
        framework_key="pedagogy",
        course_slug="",
        defaults={"status": "active", "payment_reference": f"SCHOOL-COHORT-{license_obj.cohort_code}"},
    )
    if enr.status != "active":
        enr.status = "active"
        enr.payment_reference = f"SCHOOL-COHORT-{license_obj.cohort_code}"
        enr.save(update_fields=["status", "payment_reference"])

    messages.success(
        request,
        f"Welcome, {license_obj.school_name}! Full institutional access across all 16 Primary, JSS 1–3, SS 1–3 & Teacher tracks is now unlocked."
    )
    return redirect(next_url)
