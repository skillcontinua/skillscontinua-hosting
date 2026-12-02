# C:\hosting\skillscontinua_hosting\articulation\models.py
from urllib.parse import parse_qs, urlparse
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
        default="Foundation",
    )

    communication_focus = models.TextField(
        blank=True,
        help_text="Primary communication outcomes.",
    )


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