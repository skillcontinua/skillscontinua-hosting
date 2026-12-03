import uuid
from urllib.parse import parse_qs, urlparse
from django.conf import settings
from django.db import models
from django.utils import timezone
from core.models import BaseCourse, BaseModule, BaseLesson


class ArticulationCourse(BaseCourse):

    TRACK_CHOICES = [
        ("Foundation", "Foundation Communication"),
        ("Professional", "Professional Communication"),
        ("Leadership", "Leadership & Influence"),
    ]

    track = models.CharField(
        max_length=30,
        choices=TRACK_CHOICES,
        default="Foundation",
    )

    communication_focus = models.TextField(
        blank=True,
        help_text="Primary communication outcomes.",
    )

    class Meta:
        ordering = ["id"]


class ArticulationModule(BaseModule):

    course = models.ForeignKey(
        ArticulationCourse,
        related_name="modules",
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f"{self.course.title} - {self.title}"


class ArticulationLesson(BaseLesson):

    module = models.ForeignKey(
        ArticulationModule,
        related_name="lessons",
        on_delete=models.CASCADE,
    )

    video_url = models.URLField(
        blank=True,
        null=True,
        help_text="Optional YouTube, Vimeo, or direct .mp4 tutorial URL for this lesson",
    )

    video_caption = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional caption or walkthrough notes shown beneath the video player",
    )

    speaking_exercise = models.TextField(
        blank=True,
    )

    reflection_prompt = models.TextField(
        blank=True,
    )

    @property
    def embed_video_url(self):
        """Convert standard YouTube or Vimeo watch URLs into clean embed URLs."""
        if not self.video_url:
            return ""
        url = self.video_url.strip()
        parsed = urlparse(url)
        host = (parsed.hostname or "").lower()

        if "youtube.com" in host:
            if parsed.path == "/watch":
                vid = parse_qs(parsed.query).get("v", [""])[0]
                if vid:
                    return f"https://www.youtube.com/embed/{vid}"
            if parsed.path.startswith("/shorts/"):
                vid = parsed.path.split("/shorts/")[1].split("/")[0]
                if vid:
                    return f"https://www.youtube.com/embed/{vid}"
            if parsed.path.startswith("/embed/"):
                return url
        elif "youtu.be" in host:
            vid = parsed.path.lstrip("/").split("/")[0]
            if vid:
                return f"https://www.youtube.com/embed/{vid}"
        elif "vimeo.com" in host and "player.vimeo.com" not in host:
            vid = parsed.path.lstrip("/").split("/")[0]
            if vid.isdigit():
                return f"https://player.vimeo.com/video/{vid}"

        return url

    @property
    def is_direct_video_file(self):
        if not self.video_url:
            return False
        path = urlparse(self.video_url.strip()).path.lower()
        return path.endswith((".mp4", ".webm", ".ogg"))

    def __str__(self):
        return self.title


class ArticulationPricingPlan(models.Model):
    SCOPE_CHOICES = [
        ("single_course", "Single Tier Card Unlock"),
        ("all_access", "Full 4-Card Mastery Pass (All 36 Lessons + QR Credential)"),
    ]

    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=140)
    tagline = models.CharField(max_length=255)
    scope = models.CharField(max_length=20, choices=SCOPE_CHOICES, default="single_course")
    course = models.ForeignKey(
        ArticulationCourse,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="pricing_plans",
        help_text="Target course for single-card plans; blank for All-Access Pass",
    )
    price_ngn = models.PositiveIntegerField(default=0, help_text="Price in NGN (Naira)")
    price_usd = models.DecimalField(max_digits=8, decimal_places=2, default=0, help_text="Price in USD")
    value_bullets = models.TextField(help_text="Newline-separated learner outcomes included in this plan")
    is_popular = models.BooleanField(default=False)
    includes_certificate = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "id"]

    @property
    def bullet_list(self):
        return [line.strip("•- ").strip() for line in (self.value_bullets or "").splitlines() if line.strip()]

    def __str__(self):
        return f"{self.name} (₦{self.price_ngn:,} / ${self.price_usd})"


class ArticulationEnrollment(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending Payment"),
        ("active", "Active / Paid"),
        ("revoked", "Revoked"),
    ]
    GATEWAY_CHOICES = [
        ("free", "Free Tier"),
        ("paystack", "Paystack"),
        ("stripe", "Stripe"),
        ("manual", "Admin / Scholarship Grant"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="articulation_enrollments",
    )
    plan = models.ForeignKey(
        ArticulationPricingPlan,
        on_delete=models.PROTECT,
        related_name="enrollments",
    )
    course = models.ForeignKey(
        ArticulationCourse,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="enrollments",
    )
    gateway = models.CharField(max_length=20, choices=GATEWAY_CHOICES, default="paystack")
    currency = models.CharField(max_length=10, default="NGN")
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    reference = models.CharField(max_length=120, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    activated_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def activate(self):
        if self.status != "active":
            self.status = "active"
            self.activated_at = timezone.now()
            self.save(update_fields=["status", "activated_at"])

    def __str__(self):
        return f"{self.user} -> {self.plan.name} [{self.status}]"


class ArticulationLessonProgress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="articulation_progress",
    )
    lesson = models.ForeignKey(
        ArticulationLesson,
        on_delete=models.CASCADE,
        related_name="learner_progress",
    )
    completed = models.BooleanField(default=True)
    self_rating = models.PositiveSmallIntegerField(default=5, help_text="1-5 learner confidence score")
    completed_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "lesson")
        ordering = ["-completed_at"]

    def __str__(self):
        return f"{self.user} completed {self.lesson.title}"


class ArticulationCertificate(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="articulation_certificates",
    )
    course = models.ForeignKey(
        ArticulationCourse,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="certificates",
        help_text="Specific card completed, or null for Full 36-Lesson Mastery Credential",
    )
    certificate_code = models.CharField(max_length=32, unique=True, editable=False)
    credential_title = models.CharField(max_length=255)
    issued_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-issued_at"]

    def save(self, *args, **kwargs):
        if not self.certificate_code:
            self.certificate_code = f"SC-ART-{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.certificate_code} - {self.user}"
