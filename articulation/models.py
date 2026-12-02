# C:\hosting\skillscontinua_hosting\articulation\models.py
from django.db import models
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
        default="Foundation"
    )

    communication_focus = models.TextField(
        blank=True,
        help_text="Primary communication outcomes."
    )


class ArticulationModule(BaseModule):

    course = models.ForeignKey(
        ArticulationCourse,
        related_name="modules",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.course.title} - {self.title}"


class ArticulationLesson(BaseLesson):

    module = models.ForeignKey(
        ArticulationModule,
        related_name="lessons",
        on_delete=models.CASCADE
    )

    speaking_exercise = models.TextField(
        blank=True
    )

    reflection_prompt = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.title