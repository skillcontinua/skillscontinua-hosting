# C:\hosting\skillscontinua_hosting\articulation\management\commands\seed_articulation.py
from django.core.management.base import BaseCommand
from articulation.models import (
    ArticulationCourse,
    ArticulationModule,
    ArticulationLesson,
)


class Command(BaseCommand):
    help = "Seeds the standalone Universal Articulation & Communication tracks, modules, and lessons."

    def handle(self, *args, **options):
        tier1_course, _ = ArticulationCourse.objects.update_or_create(
            slug="articulation-foundation-clarity",
            defaults={
                "title": "Articulation & Clear Speech — Tier 1: Universal Foundation",
                "pillar": "Universal Communication & Career Readiness",
                "track": "Foundation",
                "tier": "tier_1",
                "is_free_tier": True,
                "level": "Foundation",
                "language": "en",
                "duration_hours": 4,
                "credential_awarded": "Tier 1 Articulation & Clarity Readiness Record",
                "description": (
                    "FREE UNIVERSAL COURSE: Open to every learner on SkillsContinua. "
                    "Build crisp diction, controlled pacing, calm breath support, and clear "
                    "everyday explanations for interviews, clients, classrooms, and teams."
                ),
                "communication_focus": (
                    "1. Crisp consonant articulation and audible voice projection.\n"
                    "2. Controlled speaking pace (130-150 WPM) with intentional pauses.\n"
                    "3. Structuring explanations clearly using Bottom Line Up Front (BLUF)."
                ),
                "required_tools": (
                    "Quiet Practice Space, Smartphone Voice Recorder, Mirror, Notebook & Pen, Glass of Water"
                ),
                "safety_guidelines": (
                    "1. Protect personal and client privacy—omit real phone numbers, addresses, or confidential records in practice recordings.\n"
                    "2. Stay hydrated and avoid straining your throat; project from diaphragmatic breath rather than shouting."
                ),
                "field_tips_summary": (
                    "Slow down by 15% when stating numbers, prices, names, or safety steps, "
                    "and replace filler words ('um', 'like', 'you know') with a calm 1-second pause."
                ),
                "course_glossary_overview": (
                    "Diction, Diaphragmatic Breathing, Pacing, Inflection, BLUF (Bottom Line Up Front), "
                    "Active Listening, and Teach-Back Confirmation."
                ),
                "is_featured": True,
            },
        )

        mod1, _ = ArticulationModule.objects.update_or_create(
            course=tier1_course,
            order=1,
            defaults={
                "title": "Module 1: Vocal Mechanics, Diction & Intentional Pacing",
                "tier": "tier_1",
                "summary": "Breath support, consonant clarity, pacing control, and eliminating filler words.",
            },
        )

        ArticulationLesson.objects.update_or_create(
            module=mod1,
            order=1,
            defaults={
                "title": "Lesson 1: Breath Support, Crisp Diction & Pacing Control",
                "estimated_minutes": 35,
                "is_free_preview": True,
                "learning_objectives": (
                    "- Maintain upright posture and steady diaphragmatic breath support while speaking.\n"
                    "- Pronounce final consonants clearly so numbers, terms, and instructions are unmistakable.\n"
                    "- Use 1-second pauses instead of filler words when transitioning between points."
                ),
                "why_it_matters": (
                    "Whether you are explaining a repair quote, answering an interview question, or teaching a class, "
                    "clear diction and steady pacing build immediate trust and prevent costly misunderstandings."
                ),
                "core_explanation": (
                    "Articulation is physical clarity—how cleanly your breath, tongue, lips, and jaw shape each word.\n\n"
                    "THREE CORE DELIVERY HABITS:\n"
                    "1. Breath Support: Inhale steadily before speaking so your voice stays strong through the last word.\n"
                    "2. Consonant Release: Finish word endings (-t, -d, -k, -p, -s), especially on numbers ('15' vs '50') and technical terms.\n"
                    "3. Strategic Pauses: Pause 1 full second after key facts instead of filling silence with 'um' or 'you know'."
                ),
                "visual_diagram_code": (
                    "flowchart LR\n"
                    "    A[Upright Posture & Steady Inhale] --> B[Crisp Consonant Release]\n"
                    "    B --> C[Measured Pace: 130-150 WPM]\n"
                    "    C --> D[1-Second Pause & Listener Check]"
                ),
                "step_by_step_guide": (
                    "1. Stand or sit upright with relaxed shoulders and take a slow 4-second inhale.\n"
                    "2. Record yourself reading a 3-sentence introduction and a price/measurement quote at normal speed.\n"
                    "3. Listen back and circle every rushed number, dropped word ending, or filler word.\n"
                    "4. Re-record at 85% speed, pausing 1 full second after every sentence.\n"
                    "5. Compare both recordings to verify every word and digit is effortless to understand."
                ),
                "safety_and_traps": (
                    "- TRAP (Trailing Off at Sentence End): Dropping volume on the final word hides key numbers and conditions.\n"
                    "- TRAP (Rushing Under Nervousness): Fast speech makes listeners work harder and reduces perceived confidence.\n"
                    "- TRAP (Throat Strain): Push air smoothly from your diaphragm instead of forcing volume from your throat."
                ),
                "real_life_scenario": (
                    "During a phone consultation or job interview, a candidate speaks rapidly and blurs figures. "
                    "By slowing down 15%, finishing consonants, and pausing after each point, the listener follows "
                    "every detail on the first hearing."
                ),
                "practice_activity": (
                    "Record a 45-second voice note stating your name, what you do, and three clear steps "
                    "for completing a task in your field. Re-record until zero digits or endings are blurred."
                ),
                "speaking_exercise": (
                    "Read aloud twice—first slowly with crisp endings, second at conversational pace:\n"
                    "'Good morning. Today's inspection takes thirty minutes, costs fifteen thousand, and includes a written safety check.'"
                ),
                "reflection_prompt": (
                    "Which specific sounds, word endings, or filler words did you notice most when playing back your first recording?"
                ),
                "checkpoint_questions": (
                    "1. Why should you slow down when stating numbers, prices, or safety rules?\n"
                    "2. What should replace filler words like 'um' or 'you know' when pausing to think?\n"
                    "3. How does posture affect vocal projection?"
                ),
            },
        )

        ArticulationLesson.objects.update_or_create(
            module=mod1,
            order=2,
            defaults={
                "title": "Lesson 2: Structured Explanations (BLUF) & Plain-Language Clarity",
                "estimated_minutes": 40,
                "is_free_preview": True,
                "learning_objectives": (
                    "- Lead every explanation with the Bottom Line Up Front (BLUF) in one clear sentence.\n"
                    "- Translate specialist jargon into plain, everyday outcomes.\n"
                    "- Confirm mutual agreement using a concise Teach-Back question."
                ),
                "why_it_matters": (
                    "People remember the first sentence best. Leading with your conclusion before supporting details "
                    "saves time, prevents confusion, and helps clients, supervisors, and peers make fast decisions."
                ),
                "core_explanation": (
                    "Use the 3-step BLUF pattern whenever giving an update, diagnosis, or recommendation:\n\n"
                    "1. Bottom Line (1 Sentence): State the main conclusion or action immediately.\n"
                    "2. Plain Reason (1-2 Sentences): Explain why it matters in everyday language.\n"
                    "3. Next Step & Confirmation: State exact cost/time/action and ask a confirming question."
                ),
                "visual_diagram_code": (
                    "flowchart LR\n"
                    "    A[1. Bottom Line First] --> B[2. Plain-Language Reason]\n"
                    "    B --> C[3. Action, Cost & Timeline]\n"
                    "    C --> D[4. Confirm Understanding]"
                ),
                "step_by_step_guide": (
                    "1. Write down the single main takeaway the listener needs first.\n"
                    "2. Deliver that takeaway in sentence one without backstory or apologies.\n"
                    "3. Explain the cause or benefit in plain words, pairing any technical term with a simple comparison.\n"
                    "4. State the exact next step, timeline, and cost (if applicable).\n"
                    "5. Ask a confirming question such as: 'Does that plan and timeline work for you?'"
                ),
                "safety_and_traps": (
                    "- TRAP (Burying the Lead): Giving a long technical history before saying whether the problem is solved.\n"
                    "- TRAP (Unexplained Acronyms): Using specialist codes without translating them into practical impact.\n"
                    "- TRAP (Assuming Silence Means Agreement): Always ask for explicit confirmation before proceeding."
                ),
                "real_life_scenario": (
                    "Instead of reciting technical fault codes to a waiting customer, a technician says: "
                    "'We can restore full power today in one hour by replacing the worn connector for ₦12,000. Shall I go ahead?' "
                    "The customer understands immediately and approves."
                ),
                "practice_activity": (
                    "Take three technical terms from your study track or trade and rewrite each into a 2-sentence "
                    "BLUF explanation that anyone outside your field can understand immediately."
                ),
                "speaking_exercise": (
                    "Deliver a 30-second BLUF update aloud explaining a delay or repair recommendation "
                    "without using a single filler word or unexplained acronym."
                ),
                "reflection_prompt": (
                    "In your daily conversations, do you tend to start with background details or with the main point? How can BLUF improve your next update?"
                ),
                "checkpoint_questions": (
                    "1. What belongs in the very first sentence of a BLUF explanation?\n"
                    "2. How should you handle technical terms when speaking to a non-specialist?\n"
                    "3. Why close an explanation with a confirming question?"
                ),
            },
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded '{tier1_course.title}' with {ArticulationLesson.objects.filter(module=mod1).count()} lessons."
            )
        )