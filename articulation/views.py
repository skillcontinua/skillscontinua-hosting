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