from django.core.management.base import BaseCommand
from django.utils import translation
from articulation.models import (
    ArticulationCourse,
    ArticulationLesson,
    ArticulationPricingPlan,
)


class Command(BaseCommand):
    help = "Configure free/paid tier gating across the 4 Articulation Cards and seed value-anchored pricing plans."

    def handle(self, *args, **options):
        with translation.override("en"):
            c1 = ArticulationCourse.objects.get(slug="articulation-foundation-clarity")
            c2 = ArticulationCourse.objects.get(slug="articulation-digital-everyday-fluency")
            c3 = ArticulationCourse.objects.get(slug="articulation-professional-workplace")
            c4 = ArticulationCourse.objects.get(slug="articulation-leadership-public-speaking")

            # Card 1: 100% Free Foundation (zero-risk trust builder, Lessons 1-9)
            c1.tier = "tier_1"
            c1.is_free_tier = True
            c1.credential_awarded = "Tier 1 Foundation Readiness Record"
            c1.save()

            # Cards 2, 3, 4: Paid Mastery Tracks (with Lesson 1 of every module kept as Free Preview)
            c2.tier = "tier_2"
            c2.is_free_tier = False
            c2.credential_awarded = "Tier 2 Digital & Everyday Fluency Certificate"
            c2.save()

            c3.tier = "tier_2"
            c3.is_free_tier = False
            c3.credential_awarded = "Tier 3 Workplace Authority Certificate"
            c3.save()

            c4.tier = "tier_3"
            c4.is_free_tier = False
            c4.credential_awarded = "Tier 4 Executive Articulation & QR Mastery Credential"
            c4.save()

            # Ensure Lesson 1 of every module is free preview, while Lessons 2 & 3 on Cards 2-4 are Pro Unlocked
            for lesson in ArticulationLesson.objects.select_related("module__course").all():
                if lesson.module.course_id == c1.id:
                    lesson.is_free_preview = True
                else:
                    lesson.is_free_preview = (lesson.order == 1)
                lesson.save(update_fields=["is_free_preview"])

            plans = [
                {
                    "slug": "articulation-starter-foundation",
                    "name": "Tier 1 — Foundation Clarity (Card 1)",
                    "tagline": "Build daily vocal confidence, breath support, and consonant clarity at zero cost.",
                    "scope": "single_course",
                    "course": c1,
                    "price_ngn": 0,
                    "price_usd": 0,
                    "is_popular": False,
                    "includes_certificate": False,
                    "display_order": 1,
                    "value_bullets": (
                        "Full access to Card 1 (Lessons 1–9 across Modules 1–3)\n"
                        "Native MP3 audio narration in all 7 languages\n"
                        "Free preview access to Lesson 1 of every advanced module (18 free lessons total)\n"
                        "Personal vocal self-audit checklist"
                    ),
                },
                {
                    "slug": "articulation-connected-fluency-pass",
                    "name": "Tier 2 — Digital & Everyday Fluency (Card 2)",
                    "tagline": "Command phone calls, voice notes, online meetings, and recorded micro-tutorials.",
                    "scope": "single_course",
                    "course": c2,
                    "price_ngn": 7500,
                    "price_usd": 9,
                    "is_popular": False,
                    "includes_certificate": True,
                    "display_order": 2,
                    "value_bullets": (
                        "Unlocks all 9 lessons in Card 2 (Lessons 10–18)\n"
                        "Phone & low-bandwidth phonetic spelling protocols\n"
                        "Virtual meeting turn-taking & remote handoff scripts\n"
                        "Verifiable Tier 2 Digital Fluency Certificate"
                    ),
                },
                {
                    "slug": "articulation-workplace-authority-pass",
                    "name": "Tier 3 — Workplace & Negotiation Authority (Card 3)",
                    "tagline": "Win interviews, lead technical briefings, calm upset clients, and state prices without apology.",
                    "scope": "single_course",
                    "course": c3,
                    "price_ngn": 12500,
                    "price_usd": 15,
                    "is_popular": False,
                    "includes_certificate": True,
                    "display_order": 3,
                    "value_bullets": (
                        "Unlocks all 9 lessons in Card 3 (Lessons 19–27)\n"
                        "SBAR safety-critical handover & 15-minute standup templates\n"
                        "Customer de-escalation & value-first pricing frameworks\n"
                        "Verifiable Tier 3 Workplace Authority Certificate"
                    ),
                },
                {
                    "slug": "articulation-all-access-mastery",
                    "name": "Complete 36-Lesson Mastery Pass (All 4 Cards + QR Credential)",
                    "tagline": "Lifetime access to all 36 lessons across Cards 1–4 plus your verified Executive QR Credential.",
                    "scope": "all_access",
                    "course": None,
                    "price_ngn": 24500,
                    "price_usd": 29,
                    "is_popular": True,
                    "includes_certificate": True,
                    "display_order": 4,
                    "value_bullets": (
                        "Unlocks ALL 36 lessons across Cards 1, 2, 3 & 4 (Save 45% vs individual tiers)\n"
                        "Includes Card 4 Executive Presence, Impromptu PREP, Media Bridging & Keynotes (Lessons 28–36)\n"
                        "Full multilingual MP3 audio streaming across all 7 languages\n"
                        "Official Verifiable QR/ID Certificate of Articulation Mastery for CVs & LinkedIn"
                    ),
                },
            ]

            for p in plans:
                slug = p.pop("slug")
                ArticulationPricingPlan.objects.update_or_create(slug=slug, defaults=p)

        self.stdout.write(
            self.style.SUCCESS(
                f"Configured Articulation monetization: plans={ArticulationPricingPlan.objects.count()}, "
                f"free_preview_lessons={ArticulationLesson.objects.filter(is_free_preview=True).count()}, "
                f"pro_locked_lessons={ArticulationLesson.objects.filter(is_free_preview=False).count()}"
            )
        )
