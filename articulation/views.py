# C:\hosting\skillscontinua_hosting\articulation\views.py
from django.shortcuts import get_object_or_404, render
from .models import ArticulationCourse, ArticulationLesson


def home(request):
    courses = ArticulationCourse.objects.prefetch_related("modules__lessons").all()
    featured_course = courses.filter(is_featured=True).first() or courses.first()
    return render(
        request,
        "articulation/home.html",
        {
            "courses": courses,
            "featured_course": featured_course,
        },
    )


def course_detail(request, slug):
    course = get_object_or_404(
        ArticulationCourse.objects.prefetch_related("modules__lessons"),
        slug=slug,
    )
    return render(
        request,
        "articulation/course_detail.html",
        {
            "course": course,
            "modules": course.modules.all(),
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

    is_unlocked = lesson.is_free_preview or course.is_free_tier or request.user.is_staff

    return render(
        request,
        "articulation/lesson_detail.html",
        {
            "course": course,
            "lesson": lesson,
            "prev_lesson": prev_lesson,
            "next_lesson": next_lesson,
            "is_unlocked": is_unlocked,
        },
    )

from io import BytesIO
from django.http import HttpResponse, JsonResponse
from django.utils import translation as dj_translation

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

    # Map platform language codes to gTTS supported voices (Swahili 'sw', Arabic 'ar', Portuguese 'pt', French 'fr', Spanish 'es', English 'en'; Igbo uses phonetic 'yo'/'en' fallback if 'ig' unavailable)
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
            # Fallback if gTTS version lacks 'ig' code: use phonetic syllable pacing
            tts = gTTS(text=narration[:2800], lang="sw" if lang == "ig" else "en", slow=False)
            tts.write_to_fp(buf)
        buf.seek(0)
        resp = HttpResponse(buf.read(), content_type="audio/mpeg")
        resp["Cache-Control"] = "public, max-age=86400"
        return resp
    except Exception as exc:
        return JsonResponse({"error": str(exc)}, status=503)
