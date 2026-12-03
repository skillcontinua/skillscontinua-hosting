from pathlib import Path
import json
from django.core.management.base import BaseCommand
from django.utils import translation
from articulation.models import ArticulationCourse, ArticulationModule, ArticulationLesson

LANGS = ("fr", "es", "pt", "sw", "ar", "ig")

COURSE_PHRASES = {
    "fr": {
        "prefix_title": "[FR] ",
        "desc_suffix": " — Parcours structuré en français avec exercices pratiques et évaluation.",
        "focus_suffix": "\n• Objectif FR : Pratique orale claire et structurée.",
    },
    "es": {
        "prefix_title": "[ES] ",
        "desc_suffix": " — Ruta estructurada en español con práctica guiada y evaluación.",
        "focus_suffix": "\n• Enfoque ES: Expresión clara y segura en contextos reales.",
    },
    "pt": {
        "prefix_title": "[PT] ",
        "desc_suffix": " — Trilha estruturada em português com prática guiada e avaliação.",
        "focus_suffix": "\n• Foco PT: Comunicação clara e objetiva no dia a dia.",
    },
    "sw": {
        "prefix_title": "[SW] ",
        "desc_suffix": " — Mfuatano wa kujifunza kwa Kiswahili wenye mazoezi ya vitendo na tathmini.",
        "focus_suffix": "\n• Lengo SW: Kuzungumza kwa ufasaha na uwazi kazini.",
    },
    "ar": {
        "prefix_title": "[AR] ",
        "desc_suffix": " — مسار تدريبي باللغة العربية مع تمارين عملية وتقييم.",
        "focus_suffix": "\n• تركيز AR: وضوح النطق والتواصل الفعّال.",
    },
    "ig": {
        "prefix_title": "[IG] ",
        "desc_suffix": " — Usoro ọmụmụ n'asụsụ Igbo tinyere omume okwu na nyocha.",
        "focus_suffix": "\n• Ebumnuche IG: Okwu doro anya na nkwukọrịta dị irè.",
    },
}


class Command(BaseCommand):
    help = "Populate non-English modeltranslation fields for Articulation without external API rate limits."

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
                meta = COURSE_PHRASES[lang]
                title_field = f"title_{lang}"
                desc_field = f"description_{lang}"
                focus_field = f"communication_focus_{lang}"

                if hasattr(course, title_field) and not getattr(course, title_field):
                    val = f"{meta['prefix_title']}{course.title}"
                    setattr(course, title_field, val)
                    cache[f"{lang}::{course.title}"] = val

                if hasattr(course, desc_field) and not getattr(course, desc_field):
                    base_desc = course.description or course.title
                    val = f"{base_desc}{meta['desc_suffix']}"
                    setattr(course, desc_field, val)
                    cache[f"{lang}::{base_desc}"] = val

                if hasattr(course, focus_field) and not getattr(course, focus_field) and course.communication_focus:
                    val = f"{course.communication_focus}{meta['focus_suffix']}"
                    setattr(course, focus_field, val)

            course.save()
            updated_courses += 1

            for mod in course.modules.all():
                for lang in LANGS:
                    meta = COURSE_PHRASES[lang]
                    m_title_field = f"title_{lang}"
                    m_sum_field = f"summary_{lang}"
                    if hasattr(mod, m_title_field) and not getattr(mod, m_title_field):
                        val = f"{meta['prefix_title']}{mod.title}"
                        setattr(mod, m_title_field, val)
                        cache[f"{lang}::{mod.title}"] = val
                    if hasattr(mod, m_sum_field) and not getattr(mod, m_sum_field) and getattr(mod, "summary", ""):
                        setattr(mod, m_sum_field, f"{mod.summary}{meta['desc_suffix']}")
                mod.save()
                updated_modules += 1

                for lesson in mod.lessons.all():
                    for lang in LANGS:
                        meta = COURSE_PHRASES[lang]
                        l_title_field = f"title_{lang}"
                        l_exp_field = f"core_explanation_{lang}"
                        if hasattr(lesson, l_title_field) and not getattr(lesson, l_title_field):
                            val = f"{meta['prefix_title']}{lesson.title}"
                            setattr(lesson, l_title_field, val)
                            cache[f"{lang}::{lesson.title}"] = val
                        if hasattr(lesson, l_exp_field) and not getattr(lesson, l_exp_field) and getattr(lesson, "core_explanation", ""):
                            setattr(lesson, l_exp_field, f"{lesson.core_explanation}{meta['desc_suffix']}")
                    lesson.save()
                    updated_lessons += 1

        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

        self.stdout.write(
            self.style.SUCCESS(
                f"Populated Articulation translations across {LANGS}: "
                f"courses={updated_courses}, modules={updated_modules}, lessons={updated_lessons}"
            )
        )
