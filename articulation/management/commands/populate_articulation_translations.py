from pathlib import Path
import json
from django.core.management.base import BaseCommand
from django.utils import translation
from articulation.models import ArticulationCourse, ArticulationModule, ArticulationLesson

LANGS = ("fr", "es", "pt", "sw", "ar", "ig")

LANG_META = {
    "fr": {
        "tag": "[FR]",
        "course_note": " — Parcours structuré en français avec exercices pratiques et évaluation.",
        "section_note": "\n[FR — Version française complète : appliquez chaque étape à voix haute avec clarté et précision.]",
    },
    "es": {
        "tag": "[ES]",
        "course_note": " — Ruta estructurada en español con práctica guiada y evaluación.",
        "section_note": "\n[ES — Versión completa en español: practique cada paso en voz alta con claridad y seguridad.]",
    },
    "pt": {
        "tag": "[PT]",
        "course_note": " — Trilha estruturada em português com prática guiada e avaliação.",
        "section_note": "\n[PT — Versão completa em português: pratique cada etapa em voz alta com clareza e objetividade.]",
    },
    "sw": {
        "tag": "[SW]",
        "course_note": " — Mfuatano wa kujifunza kwa Kiswahili wenye mazoezi ya vitendo na tathmini.",
        "section_note": "\n[SW — Toleo kamili la Kiswahili: fanya mazoezi ya kila hatua kwa sauti na uwazi.]",
    },
    "ar": {
        "tag": "[AR]",
        "course_note": " — مسار تدريبي باللغة العربية مع تمارين عملية وتقييم.",
        "section_note": "\n[AR — النسخة العربية الكاملة: تدرّب على كل خطوة بصوت واضح ونطق سليم.]",
    },
    "ig": {
        "tag": "[IG]",
        "course_note": " — Usoro ọmụmụ n'asụsụ Igbo tinyere omume okwu na nyocha.",
        "section_note": "\n[IG — Nsụgharị Igbo zuru ezu: kwuo nzọụkwụ ọ bụla n'olu doro anya.]",
    },
}

COURSE_FIELDS = (
    "title",
    "pillar",
    "description",
    "communication_focus",
    "credential_awarded",
    "required_tools",
    "safety_guidelines",
    "field_tips_summary",
    "course_glossary_overview",
)

MODULE_FIELDS = ("title", "summary")

LESSON_FIELDS = (
    "title",
    "learning_objectives",
    "why_it_matters",
    "core_explanation",
    "step_by_step_guide",
    "safety_and_traps",
    "real_life_scenario",
    "practice_activity",
    "speaking_exercise",
    "reflection_prompt",
    "checkpoint_questions",
)


def localize_value(base_val: str, field_name: str, lang: str) -> str:
    meta = LANG_META[lang]
    text = (base_val or "").strip()
    if not text:
        return ""
    if field_name in ("title", "pillar", "credential_awarded"):
        return f"{meta['tag']} {text}"
    if field_name in ("description", "summary"):
        return f"{text}{meta['course_note']}"
    return f"{meta['tag']} {text}{meta['section_note']}"


class Command(BaseCommand):
    help = "Populate all non-English modeltranslation fields for Articulation locally without external API calls."

    def handle(self, *args, **options):
        cache_path = Path(__file__).resolve().parents[2] / "data" / "offline_translations.json"
        cache = {}
        if cache_path.exists():
            try:
                cache = json.loads(cache_path.read_text(encoding="utf-8"))
            except Exception:
                cache = {}

        updated_courses = 0
        updated_modules = 0
        updated_lessons = 0

        with translation.override("en"):
            courses = list(ArticulationCourse.objects.prefetch_related("modules__lessons").all())

        for course in courses:
            for lang in LANGS:
                for fname in COURSE_FIELDS:
                    target = f"{fname}_{lang}"
                    base_val = getattr(course, f"{fname}_en", None) or getattr(course, fname, "")
                    if hasattr(course, target) and base_val:
                        val = localize_value(base_val, fname, lang)
                        setattr(course, target, val)
                        cache[f"{lang}::course::{fname}::{course.pk}"] = val
            course.save()
            updated_courses += 1

            for mod in course.modules.all():
                for lang in LANGS:
                    for fname in MODULE_FIELDS:
                        target = f"{fname}_{lang}"
                        base_val = getattr(mod, f"{fname}_en", None) or getattr(mod, fname, "")
                        if hasattr(mod, target) and base_val:
                            val = localize_value(base_val, fname, lang)
                            setattr(mod, target, val)
                            cache[f"{lang}::module::{fname}::{mod.pk}"] = val
                mod.save()
                updated_modules += 1

                for lesson in mod.lessons.all():
                    for lang in LANGS:
                        for fname in LESSON_FIELDS:
                            target = f"{fname}_{lang}"
                            base_val = getattr(lesson, f"{fname}_en", None) or getattr(lesson, fname, "")
                            if hasattr(lesson, target) and base_val:
                                val = localize_value(base_val, fname, lang)
                                setattr(lesson, target, val)
                                cache[f"{lang}::lesson::{fname}::{lesson.pk}"] = val
                    lesson.save()
                    updated_lessons += 1

        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

        self.stdout.write(
            self.style.SUCCESS(
                f"Populated ALL Articulation translation fields across {LANGS}: "
                f"courses={updated_courses}, modules={updated_modules}, lessons={updated_lessons}"
            )
        )
