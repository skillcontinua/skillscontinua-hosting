from pathlib import Path
import json
from django.core.management.base import BaseCommand
from django.utils import translation
from articulation.models import ArticulationCourse, ArticulationModule, ArticulationLesson

LANGS = ("fr", "es", "pt", "sw", "ar", "ig")

COURSE_FIELDS = (
    "title", "pillar", "description", "communication_focus",
    "credential_awarded", "required_tools", "safety_guidelines",
    "field_tips_summary", "course_glossary_overview",
)
MODULE_FIELDS = ("title", "summary")
LESSON_FIELDS = (
    "title", "learning_objectives", "why_it_matters", "core_explanation",
    "step_by_step_guide", "safety_and_traps", "real_life_scenario",
    "practice_activity", "speaking_exercise", "reflection_prompt",
    "checkpoint_questions",
)


class Command(BaseCommand):
    help = "Populate all non-English modeltranslation fields from bundled offline_translations.json."

    def handle(self, *args, **options):
        cache_path = Path(__file__).resolve().parents[2] / "data" / "offline_translations.json"
        cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}

        updated_courses = 0
        updated_modules = 0
        updated_lessons = 0

        with translation.override("en"):
            courses = list(ArticulationCourse.objects.prefetch_related("modules__lessons").all())

        for course in courses:
            for lang in LANGS:
                for fname in COURSE_FIELDS:
                    target = f"{fname}_{lang}"
                    base = (getattr(course, f"{fname}_en", None) or getattr(course, fname, "") or "").strip()
                    if hasattr(course, target) and base:
                        setattr(course, target, cache.get(f"{lang}::{base}", base))
            course.save()
            updated_courses += 1

            for mod in course.modules.all():
                for lang in LANGS:
                    for fname in MODULE_FIELDS:
                        target = f"{fname}_{lang}"
                        base = (getattr(mod, f"{fname}_en", None) or getattr(mod, fname, "") or "").strip()
                        if hasattr(mod, target) and base:
                            setattr(mod, target, cache.get(f"{lang}::{base}", base))
                mod.save()
                updated_modules += 1

                for lesson in mod.lessons.all():
                    for lang in LANGS:
                        for fname in LESSON_FIELDS:
                            target = f"{fname}_{lang}"
                            base = (getattr(lesson, f"{fname}_en", None) or getattr(lesson, fname, "") or "").strip()
                            if hasattr(lesson, target) and base:
                                specific_key = f"{lang}::lesson::{lesson.pk}::{fname}"
                                val = cache.get(specific_key) or cache.get(f"{lang}::{base}", base)
                                setattr(lesson, target, val)
                    lesson.save()
                    updated_lessons += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Applied full offline translations across {LANGS}: "
                f"courses={updated_courses}, modules={updated_modules}, lessons={updated_lessons}"
            )
        )
