# File path: C:\hosting\skillscontinua_hosting\pedagogy\models.py
from django.db import models
from core.models import BaseCourse, BaseModule, BaseLesson

class PedagogicCourse(BaseCourse):
    GRADE_CHOICES = [
        ('Primary', 'Primary School (Ages 6–11)'),
        ('Junior_Secondary', 'Junior Secondary (Ages 12–14)'),
        ('Senior_Secondary', 'Senior Secondary (Ages 15–18)'),
    ]
    grade_level = models.CharField(max_length=30, choices=GRADE_CHOICES, default='Primary')
    guardian_guidance_notes = models.TextField(blank=True, null=True, help_text="Notes for parents or teachers supervising the child")

class PedagogicModule(BaseModule):
    course = models.ForeignKey(PedagogicCourse, related_name='modules', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.course.title} - {self.title}"

class PedagogicLesson(BaseLesson):
    module = models.ForeignKey(PedagogicModule, related_name='lessons', on_delete=models.CASCADE)
    interactive_activity_hint = models.TextField(blank=True, null=True, help_text="Fun game, puzzle, or visual exercise for young learners")

    def __str__(self):
        return self.title

from django.conf import settings
from django.utils import timezone


class SchoolCohortLicense(models.Model):
    school_name = models.CharField(max_length=200)
    city_state = models.CharField(max_length=150, default="Owerri, Imo State, Nigeria")
    cohort_code = models.CharField(max_length=40, unique=True, db_index=True)
    tier_name = models.CharField(max_length=120, default="Standard School Campus License")
    max_seats = models.PositiveIntegerField(default=100)
    redeemed_users = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name="school_cohort_licenses")
    expires_on = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.school_name} ({self.cohort_code})"

    @property
    def seats_used(self):
        return self.redeemed_users.count()

    @property
    def seats_remaining(self):
        return max(0, self.max_seats - self.seats_used)

    def is_valid_now(self):
        if not self.is_active:
            return False
        if self.expires_on and self.expires_on < timezone.localdate():
            return False
        return True
