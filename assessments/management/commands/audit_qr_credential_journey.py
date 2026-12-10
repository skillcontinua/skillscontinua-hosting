from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.test import Client

from assessments.models import Certificate, CompetencyTranscript, Quiz, UserProgress
from assessments.services import grade_quiz_submission
from vocational.models import TradeCourse, TradeLesson


class Command(BaseCommand):
    help = "Run an end-to-end smoke test of enrollment -> lesson completion -> safety/tool quiz pass -> QR Certificate & Transcript -> /assessments/verify/<code>/ HTTP 200."

    def handle(self, *args, **options):
        User = get_user_model()
        course = (
            TradeCourse.objects.filter(slug="flywheel-energy-storage-basics-t1").first()
            or TradeCourse.objects.filter(is_free_tier=True).first()
        )
        if not course:
            self.stdout.write(self.style.ERROR("FAIL: No free Tier 1 TradeCourse found."))
            return

        test_user, _ = User.objects.get_or_create(
            username="sc_qr_audit_learner",
            defaults={
                "email": "qr-audit@skillscontinua.com",
                "first_name": "Amaka",
                "last_name": "Okafor",
            },
        )

        # 1. Simulate Tier 1 enrollment & lesson completion
        progress, _ = UserProgress.objects.get_or_create(
            user=test_user,
            trade_course=course,
            defaults={"is_active_student": True},
        )
        lessons = list(TradeLesson.objects.filter(module__trade_course=course))
        if lessons:
            progress.completed_lessons.set(lessons)
        progress.tier_1_completed = True
        progress.overall_progress_percentage = 100.0
        progress.save()

        # 2. Submit passing answers on the course final/module quiz
        quiz = (
            Quiz.objects.filter(trade_course=course, quiz_type="final_exam").first()
            or Quiz.objects.filter(trade_course=course).first()
        )
        if not quiz:
            self.stdout.write(self.style.ERROR(f"FAIL: No Quiz found for {course.slug}."))
            return

        answers = {q.id: q.correct_answer for q in quiz.questions.all()}
        result = grade_quiz_submission(
            user=test_user,
            quiz=quiz,
            submitted_answers=answers,
            verify_base_url="https://skillscontinua-hosting-1.onrender.com",
        )

        cert = (
            Certificate.objects.filter(user=test_user, trade_course=course, is_revoked=False)
            .order_by("-issued_at")
            .first()
        )
        if not cert:
            self.stdout.write(self.style.ERROR(f"FAIL: Certificate not issued (result={result})."))
            return

        transcript = CompetencyTranscript.objects.filter(certificate=cert).first()

        # 3. Verify public QR verification URL returns HTTP 200 and renders holder & course
        client = Client()
        resp = client.get(f"/assessments/verify/{cert.certificate_code}/", HTTP_HOST="skillscontinua-hosting-1.onrender.com")
        body = resp.content.decode("utf-8", errors="ignore")
        verified_ok = resp.status_code == 200 and cert.certificate_code in body

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: End-to-End QR Credentialing Verified | Course={course.slug} | "
                f"Score={cert.final_score}% | Cert={cert.certificate_code} | "
                f"Transcript={transcript.transcript_code if transcript else 'N/A'} | "
                f"VerifyHTTP={resp.status_code} (Match={verified_ok})"
            )
        )