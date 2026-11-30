from decimal import Decimal
from django.core.management.base import BaseCommand
from assessments.models import Quiz, Question
from commerce.models import PriceTier
from vocational.models import TradeCourse, TradeLesson


class Command(BaseCommand):
    help = "Idempotently seeds lesson-level formative checkpoint quizzes and default NGN PriceTier rows for paid tiers."

    def handle(self, *args, **options):
        q_created = 0
        for lesson in TradeLesson.objects.select_related("module__trade_course"):
            course = lesson.module.trade_course
            quiz, created = Quiz.objects.get_or_create(
                lesson=lesson,
                defaults={
                    "title": f"Checkpoint: {lesson.title}",
                    "tier": course.tier,
                    "trade_course": course,
                    "trade_module": lesson.module,
                    "quiz_type": "formative",
                    "passing_score_percentage": 75,
                    "time_limit_minutes": 10,
                    "instructions": f"Confirm core safety, setup, and verification rules for {lesson.title}.",
                },
            )
            if created:
                q_created += 1
            if not quiz.questions.exists():
                Question.objects.create(
                    quiz=quiz,
                    order=1,
                    is_scenario_question=False,
                    text=f'Before starting practical work in "{lesson.title}", what is the priority field rule?',
                    option_a="Skip safety and meter/tool checks to save time",
                    option_b="Verify safety isolation, tool readiness, and baseline specs first",
                    option_c="Apply maximum load or force immediately",
                    option_d="Ignore manufacturer or client guidelines",
                    correct_answer="B",
                    explanation="Checking safety controls and baseline specs first prevents damage, injury, and rework.",
                )
                Question.objects.create(
                    quiz=quiz,
                    order=2,
                    is_scenario_question=True,
                    text=f'After completing the hands-on drill for "{lesson.title}", how do you confirm quality before sign-off?',
                    option_a="Assume the result works without testing",
                    option_b="Leave tools and debris in place",
                    option_c="Run verification checks, confirm expected output, and log findings",
                    option_d="Only check cosmetic appearance",
                    correct_answer="C",
                    explanation="Structured verification and logging confirm reliability and catch faults early.",
                )

        p_created = 0
        for course in TradeCourse.objects.exclude(tier="tier_1"):
            default_price = Decimal("5000.00") if course.tier == "tier_2" else Decimal("15000.00")
            _, created = PriceTier.objects.get_or_create(
                trade_course=course,
                tier=course.tier,
                defaults={
                    "price_amount": default_price,
                    "currency": "NGN",
                    "is_active": True,
                    "notes": "Default vocational tier pricing",
                },
            )
            if created:
                p_created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {q_created} lesson quizzes and {p_created} price tiers "
                f"(Total quizzes: {Quiz.objects.count()}, Total price tiers: {PriceTier.objects.count()})."
            )
        )
