from pathlib import Path
import json
import re
from django.core.management.base import BaseCommand
from django.utils import translation
from articulation.models import ArticulationCourse, ArticulationModule, ArticulationLesson
from articulation.management.commands.expand_articulation_curriculum import (
    LANGS,
    translate_title_str,
    build_rich_localized_lesson,
)

FOUR_CARD_SPECS = [
    {
        "slug": "articulation-foundation-clarity",
        "order": 1,
        "title": "Articulation & Clear Speech — Tier 1: Universal Foundation",
        "pillar": "Vocal Mechanics, Consonant Precision, Vowel Resonance & Cross-Accent Rhythm (Lessons 1–9)",
        "summary": "Build unshakeable vocal clarity from the ground up: diaphragmatic breath support, crisp consonants, open vowel projection, and syllable rhythm.",
    },
    {
        "slug": "articulation-digital-everyday-fluency",
        "order": 2,
        "title": "Digital, Telephone & Everyday Fluency — Tier 2: Connected Clarity",
        "pillar": "Structured Everyday Explanations, Active Listening, Phone/Voice Notes & Virtual Meetings (Lessons 10–18)",
        "summary": "Communicate unmistakably across in-person conversations, phone calls, voice notes, online meetings, and recorded micro-tutorials.",
    },
    {
        "slug": "articulation-professional-workplace",
        "order": 3,
        "title": "Professional & Workplace Mastery — Tier 3: Applied Authority",
        "pillar": "Technical Briefings, Shift Handovers, Standups, Client De-Escalation & Negotiation (Lessons 19–27)",
        "summary": "Lead high-trust workplace briefings, translate technical concepts for stakeholders, calm upset clients, and state prices without apology.",
    },
    {
        "slug": "articulation-leadership-public-speaking",
        "order": 4,
        "title": "Executive Presence, Keynotes & Leadership — Tier 4: Mastery",
        "pillar": "Public Speaking, Impromptu PREP, Media Bridging, Panel Dynamics & Capstone Address (Lessons 28–36)",
        "summary": "Command stages, panels, and international audiences with structured storytelling, calm impromptu Q&A, and a capstone leadership address.",
    },
]

CARD_TITLE_TRANSLATIONS = {
    "ig": [
        ("Articulation & Clear Speech — Tier 1: Universal Foundation", "Nkwupụta Okwu Doro Anya — Ọkwa 1: Ntọala Zuru Oke (Nkuzi 1–9)"),
        ("Digital, Telephone & Everyday Fluency — Tier 2: Connected Clarity", "Nkwukọrịta Ekwentị, Dijitalụ na Kwa Ụbọchị — Ọkwa 2: Ido Anya Jikọtara Ọnụ (Nkuzi 10–18)"),
        ("Professional & Workplace Mastery — Tier 3: Applied Authority", "Nka Ọrụ na Azụmahịa — Ọkwa 3: Ikike A Na-etinye N'ọrụ (Nkuzi 19–27)"),
        ("Executive Presence, Keynotes & Leadership — Tier 4: Mastery", "Ọnọdụ Nduzi na Okwu Isi N'ihu Ọha — Ọkwa 4: Ọkachamara Zuru Oke (Nkuzi 28–36)"),
    ],
    "pt": [
        ("Articulation & Clear Speech — Tier 1: Universal Foundation", "Articulação e Fala Clara — Nível 1: Base Universal (Lições 1–9)"),
        ("Digital, Telephone & Everyday Fluency — Tier 2: Connected Clarity", "Fluência Digital, Telefônica e Cotidiana — Nível 2: Clareza Conectada (Lições 10–18)"),
        ("Professional & Workplace Mastery — Tier 3: Applied Authority", "Comunicação Profissional e no Trabalho — Nível 3: Autoridade Aplicada (Lições 19–27)"),
        ("Executive Presence, Keynotes & Leadership — Tier 4: Mastery", "Presença Executiva, Palestras e Liderança — Nível 4: Maestria (Lições 28–36)"),
    ],
    "fr": [
        ("Articulation & Clear Speech — Tier 1: Universal Foundation", "Articulation et Élocution Claire — Niveau 1 : Base Universelle (Leçons 1–9)"),
        ("Digital, Telephone & Everyday Fluency — Tier 2: Connected Clarity", "Aisance Numérique, Téléphonique et Quotidienne — Niveau 2 : Clarté Connectée (Leçons 10–18)"),
        ("Professional & Workplace Mastery — Tier 3: Applied Authority", "Maîtrise Professionnelle et au Travail — Niveau 3 : Autorité Appliquée (Leçons 19–27)"),
        ("Executive Presence, Keynotes & Leadership — Tier 4: Mastery", "Présence Exécutive, Conférences et Leadership — Niveau 4 : Maîtrise (Leçons 28–36)"),
    ],
    "es": [
        ("Articulation & Clear Speech — Tier 1: Universal Foundation", "Articulación y Habla Clara — Nivel 1: Base Universal (Lecciones 1–9)"),
        ("Digital, Telephone & Everyday Fluency — Tier 2: Connected Clarity", "Fluidez Digital, Telefónica y Cotidiana — Nivel 2: Claridad Conectada (Lecciones 10–18)"),
        ("Professional & Workplace Mastery — Tier 3: Applied Authority", "Dominio Profesional y Laboral — Nivel 3: Autoridad Aplicada (Lecciones 19–27)"),
        ("Executive Presence, Keynotes & Leadership — Tier 4: Mastery", "Presencia Ejecutiva, Conferencias y Liderazgo — Nivel 4: Maestría (Lecciones 28–36)"),
    ],
    "sw": [
        ("Articulation & Clear Speech — Tier 1: Universal Foundation", "Ufasaha wa Matamshi na Hotuba Wazi — Ngazi ya 1: Msingi wa Jumla (Masomo 1–9)"),
        ("Digital, Telephone & Everyday Fluency — Tier 2: Connected Clarity", "Ufasaha wa Simu, Dijitali na Kila Siku — Ngazi ya 2: Uwazi wa Mawasiliano (Masomo 10–18)"),
        ("Professional & Workplace Mastery — Tier 3: Applied Authority", "Umahiri wa Mawasiliano Kazini — Ngazi ya 3: Mamlaka ya Vitendo (Masomo 19–27)"),
        ("Executive Presence, Keynotes & Leadership — Tier 4: Mastery", "Hadhi ya Uongozi na Hotuba Kuu — Ngazi ya 4: Umahiri Mkuu (Masomo 28–36)"),
    ],
    "ar": [
        ("Articulation & Clear Speech — Tier 1: Universal Foundation", "النطق السليم والحديث الواضح — المستوى الأول: الأساس الشامل (الدروس 1–9)"),
        ("Digital, Telephone & Everyday Fluency — Tier 2: Connected Clarity", "الطلاقة الرقمية والهاتفية واليومية — المستوى الثاني: الوضوح المتصل (الدروس 10–18)"),
        ("Professional & Workplace Mastery — Tier 3: Applied Authority", "الإتقان المهني وفي بيئة العمل — المستوى الثالث: القيادة التطبيقية (الدروس 19–27)"),
        ("Executive Presence, Keynotes & Leadership — Tier 4: Mastery", "الحضور القيادي والخطابة الرئيسية — المستوى الرابع: الإتقان المتقدم (الدروس 28–36)"),
    ],
}


def strip_prefix(title: str) -> str:
    return re.sub(r"^(Lesson|Module)\s+\d+\s*:\s*", "", (title or "").strip(), flags=re.IGNORECASE)


class Command(BaseCommand):
    help = "Organize the 36 Articulation lessons cleanly across 4 Cards (4 courses x 3 modules x 3 lessons = 36 continuous lessons)."

    def handle(self, *args, **options):
        course_field_map = {
            f.name: f for f in ArticulationCourse._meta.get_fields() if hasattr(f, "attname")
        }

        def fit_field(fname, val):
            f = course_field_map.get(fname)
            max_len = getattr(f, "max_length", None)
            if isinstance(val, str) and max_len and len(val) > max_len:
                return val[: max_len - 1].rstrip()
            return val

        with translation.override("en"):
            template_course = ArticulationCourse.objects.order_by("id").first()
            existing_by_slug = {c.slug: c for c in ArticulationCourse.objects.all()}
            cards = []
            for spec in FOUR_CARD_SPECS:
                course = existing_by_slug.get(spec["slug"])
                payload = {
                    "slug": spec["slug"],
                    "title": spec["title"],
                    "pillar": spec["pillar"],
                    "summary": spec["summary"],
                    "description": spec["summary"],
                    "duration_hours": 6,
                    "order": spec["order"],
                    "is_published": True,
                }
                if not course:
                    create_kwargs = {}
                    # Copy any non-unique required fields from template_course first
                    if template_course:
                        for fname, f in course_field_map.items():
                            if fname in ("id", "pk", "slug"):
                                continue
                            val = getattr(template_course, fname, None)
                            if val is not None:
                                create_kwargs[fname] = val
                    for k, v in payload.items():
                        if k in course_field_map:
                            create_kwargs[k] = fit_field(k, v)
                    course = ArticulationCourse.objects.create(**create_kwargs)
                else:
                    for k, v in payload.items():
                        if k in course_field_map and k != "slug":
                            setattr(course, k, fit_field(k, v))
                    course.save()
                cards.append(course)

            # Collect all 12 modules ordered logically by their current position
            all_modules = list(
                ArticulationModule.objects.select_related("course").order_by("course__id", "order", "id")
            )
            if len(all_modules) != 12:
                self.stdout.write(self.style.WARNING(f"Expected 12 modules, found {len(all_modules)}."))

            # Distribute 3 modules per card (Card 1: M1-3, Card 2: M4-6, Card 3: M7-9, Card 4: M10-12)
            # And number Modules 1..12 and Lessons 1..36 continuously without any gaps!
            lesson_num = 0
            for mod_idx, mod in enumerate(all_modules, start=1):
                target_card = cards[min((mod_idx - 1) // 3, len(cards) - 1)]
                mod.course = target_card
                mod.order = ((mod_idx - 1) % 3) + 1
                clean_mod_title = strip_prefix(mod.title)
                mod.title = f"Module {mod_idx}: {clean_mod_title}"
                mod.save()

                lessons = list(mod.lessons.order_by("order", "id"))
                for l_pos, lesson in enumerate(lessons, start=1):
                    lesson_num += 1
                    lesson.order = l_pos
                    clean_lesson_title = strip_prefix(lesson.title)
                    lesson.title = f"Lesson {lesson_num}: {clean_lesson_title}"
                    lesson.is_free_preview = (l_pos == 1)
                    lesson.save()

        # Rebuild offline_translations.json cleanly for all 4 cards, 12 modules, and 36 lessons
        cache_path = Path(__file__).resolve().parents[2] / "data" / "offline_translations.json"
        cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}

        with translation.override("en"):
            refreshed_cards = list(ArticulationCourse.objects.prefetch_related("modules__lessons").order_by("id"))

        seq_lesson = 0
        for card in refreshed_cards:
            c_title_en = (getattr(card, "title_en", None) or card.title or "").strip()
            c_pillar_en = (getattr(card, "pillar_en", None) or getattr(card, "pillar", "") or "").strip()
            for lang in LANGS:
                loc_c_title = c_title_en
                for src, dst in CARD_TITLE_TRANSLATIONS.get(lang, []):
                    if src.lower() == c_title_en.lower():
                        loc_c_title = dst
                        break
                if c_title_en:
                    cache[f"{lang}::{c_title_en}"] = loc_c_title
                if c_pillar_en:
                    cache[f"{lang}::{c_pillar_en}"] = translate_title_str(c_pillar_en, lang)

            for mod in card.modules.order_by("order", "id"):
                m_title_en = (getattr(mod, "title_en", None) or mod.title or "").strip()
                m_sum_en = (getattr(mod, "summary_en", None) or mod.summary or "").strip()
                for lang in LANGS:
                    if m_title_en:
                        cache[f"{lang}::{m_title_en}"] = translate_title_str(m_title_en, lang)
                    if m_sum_en:
                        cache[f"{lang}::{m_sum_en}"] = translate_title_str(m_sum_en, lang)

                for lesson in mod.lessons.order_by("order", "id"):
                    seq_lesson += 1
                    l_title_en = (getattr(lesson, "title_en", None) or lesson.title or "").strip()
                    for lang in LANGS:
                        loc_l_title = translate_title_str(l_title_en, lang)
                        cache[f"{lang}::lesson::{lesson.pk}::title"] = loc_l_title
                        if l_title_en:
                            cache[f"{lang}::{l_title_en}"] = loc_l_title
                        bundle = build_rich_localized_lesson(lang, seq_lesson, loc_l_title)
                        for b_field, b_val in bundle.items():
                            cache[f"{lang}::lesson::{lesson.pk}::{b_field}"] = b_val

        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

        self.stdout.write(
            self.style.SUCCESS(
                f"Rebalanced Articulation into 4 Cards: courses={ArticulationCourse.objects.count()}, "
                f"modules={ArticulationModule.objects.count()}, lessons={ArticulationLesson.objects.count()} (Lesson 1..{seq_lesson})"
            )
        )
