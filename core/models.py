from django.conf import settings
# File path: C:\hosting\skillscontinua_hosting\core\models.py
from django.db import models


class BaseCourse(models.Model):
    LEVEL_CHOICES = [
        ("Foundation", "Foundation / Beginner"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced / Professional"),
    ]

    TIER_CHOICES = [
        ("tier_1", "Tier 1 — Free Foundation & Value Preview"),
        ("tier_2", "Tier 2 — Affordable Practical Proficiency"),
        ("tier_3", "Tier 3 — Professional Mastery & QR Credential"),
    ]

    LANGUAGE_CHOICES = [
        ("en", "English"),
        ("fr", "French"),
        ("ig", "Igbo"),
        ("sw", "Swahili"),
        ("ar", "Arabic"),
        ("es", "Spanish"),
        ("pt", "Portuguese"),
    ]

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    pillar = models.CharField(
        max_length=100, help_text="e.g., Agriculture, Business, IT, Education, Solar"
    )
    description = models.TextField()

    # 3-Tier Monetization & Credential Alignment
    tier = models.CharField(
        max_length=20,
        choices=TIER_CHOICES,
        default="tier_1",
        help_text="Tier 1 (Free preview), Tier 2 (Affordable proficiency), Tier 3 (Professional + QR credential)",
    )
    is_free_tier = models.BooleanField(
        default=True,
        help_text="True for Tier 1 free access; False for paid Tier 2/3 tracks",
    )
    credential_awarded = models.CharField(
        max_length=255,
        blank=True,
        help_text="e.g., Tier 1 Readiness Record, Tier 2 Proficiency Certificate, Tier 3 Master QR Certificate & Transcript",
    )

    level = models.CharField(
        max_length=50, choices=LEVEL_CHOICES, default="Foundation"
    )
    language = models.CharField(
        max_length=5, choices=LANGUAGE_CHOICES, default="en"
    )
    duration_hours = models.PositiveIntegerField(
        help_text="Estimated completion duration in hours"
    )

    # Readiness, Safety, Field Tips & Glossary Support
    required_tools = models.TextField(
        blank=True,
        help_text="Required tools, software, materials, or workspace setup for this course",
    )
    safety_guidelines = models.TextField(
        blank=True,
        help_text="Safety protocols, operational warnings, and risk controls",
    )
    field_tips_summary = models.TextField(
        blank=True,
        help_text="High-value practical tips and common 'real-life traps' to avoid",
    )
    course_glossary_overview = models.TextField(
        blank=True,
        help_text="End-of-course or early-access glossary and reference guide covering scope, terms, tools, and safety",
    )

    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True
        ordering = ["tier", "title"]

    def __str__(self):
        return f"{self.title} [{self.get_tier_display()}] ({self.language.upper()})"


class BaseModule(models.Model):
    TIER_CHOICES = BaseCourse.TIER_CHOICES

    title = models.CharField(max_length=255)
    tier = models.CharField(
        max_length=20,
        choices=TIER_CHOICES,
        default="tier_1",
        help_text="Indicates which tier this module belongs to",
    )
    summary = models.TextField(
        blank=True,
        help_text="Module overview, practical outcomes, and assessment notes",
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        abstract = True
        ordering = ["order", "id"]


class BaseLesson(models.Model):
    title = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=0)
    estimated_minutes = models.PositiveIntegerField(
        default=30,
        help_text="Estimated study and hands-on practice time in minutes",
    )
    is_free_preview = models.BooleanField(
        default=False,
        help_text="Allow free preview access even within a paid tier course",
    )

    # Practical Mastery & Field Execution Structure
    learning_objectives = models.TextField(
        help_text="Exact measurable outcomes the learner will achieve"
    )
    why_it_matters = models.TextField(
        help_text="Connection to income, employability, safety, or real-world problem solving"
    )
    core_explanation = models.TextField(
        help_text="Clear, structured teaching content, concepts, and reference tables"
    )
    visual_diagram_code = models.TextField(
        blank=True,
        null=True,
        help_text="Optional Mermaid.js diagram code, schematic notes, image/video reference, or visual guide",
    )
    step_by_step_guide = models.TextField(
        help_text="Exact step-by-step execution procedure"
    )
    safety_and_traps = models.TextField(
        blank=True,
        help_text="Safety warnings and common real-life mistakes ('traps') to watch out for",
    )
    real_life_scenario = models.TextField(
        help_text="Simulated workplace, client, or fault-handling scenario"
    )
    practice_activity = models.TextField(
        help_text="Immediate hands-on exercise to reinforce retentive learning"
    )
    checkpoint_questions = models.TextField(
        blank=True,
        help_text="Quick self-test questions to verify understanding before advancing",
    )
    downloadable_resource_url = models.URLField(
        blank=True,
        null=True,
        help_text="Permanent offline PDF checklist, blueprint, or cheat sheet URL",
    )

    class Meta:
        abstract = True
        ordering = ["order", "id"]

class FrameworkEnrollment(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending Payment"),
        ("active", "Active — Unlocked"),
        ("cancelled", "Cancelled"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="framework_enrollments")
    framework_key = models.CharField(max_length=30)  # pedagogy, andragogy, heutagogy, cybergogy
    course_slug = models.CharField(max_length=255, blank=True, help_text="Blank = All-Access Pass for this framework")
    plan_title = models.CharField(max_length=255)
    gateway = models.CharField(max_length=30, default="paystack")
    currency = models.CharField(max_length=10, default="NGN")
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    reference = models.CharField(max_length=120, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    activated_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def activate(self):
        from django.utils import timezone
        if self.status != "active":
            self.status = "active"
            self.activated_at = timezone.now()
            self.save(update_fields=["status", "activated_at"])


class FrameworkLessonProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="framework_progress")
    framework_key = models.CharField(max_length=30)
    lesson_id = models.PositiveIntegerField()
    completed = models.BooleanField(default=True)
    self_rating = models.PositiveSmallIntegerField(default=5)
    completed_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "framework_key", "lesson_id")


class FrameworkCertificate(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="framework_certificates")
    framework_key = models.CharField(max_length=30)
    course_slug = models.CharField(max_length=255, blank=True)
    credential_title = models.CharField(max_length=255)
    certificate_code = models.CharField(max_length=40, unique=True, blank=True)
    issued_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-issued_at"]

    def save(self, *args, **kwargs):
        if not self.certificate_code:
            import uuid
            prefix = self.framework_key[:3].upper()
            self.certificate_code = f"SC-{prefix}-{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)


class VisitorFeedback(models.Model):
    FEEDBACK_TYPE_CHOICES = [
        ("opinion", "Opinion / General Impression"),
        ("criticism", "Constructive Criticism / Issue"),
        ("curriculum", "Course / Glossary Suggestion"),
        ("partnership", "Institutional / Partner Input"),
    ]

    feedback_type = models.CharField(max_length=25, choices=FEEDBACK_TYPE_CHOICES, default="opinion")
    visitor_name = models.CharField(max_length=120, blank=True)
    visitor_email = models.EmailField(blank=True)
    page_path = models.CharField(max_length=500, blank=True)
    page_title = models.CharField(max_length=255, blank=True)
    language_code = models.CharField(max_length=10, default="en")
    rating = models.PositiveSmallIntegerField(default=5)
    message = models.TextField()
    is_reviewed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"[{self.get_feedback_type_display()}] {self.visitor_name or 'Anonymous'} ({self.page_path or '/'})"
