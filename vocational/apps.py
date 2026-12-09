from django.apps import AppConfig
from django.db.models.signals import post_migrate


def _auto_seed_priority_curricula(sender, **kwargs):
    if kwargs.get("using", "default") != "default":
        return
    try:
        from django.core.management import call_command
        from vocational.models import TradeCourse

        seeded_any = False
        if not TradeCourse.objects.filter(
            slug="workstation-server-hardware-tier-1-foundation"
        ).exists():
            call_command("seed_workstation_server_hardware")
            seeded_any = True

        if not TradeCourse.objects.filter(
            slug="workshop-instructor-methodology-tier-1-foundation"
        ).exists():
            call_command("seed_workshop_instructor_methodology")
            seeded_any = True

        if seeded_any:
            call_command("populate_partnerships_translations")
    except Exception:
        pass


class VocationalConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "vocational"

    def ready(self):
        post_migrate.connect(
            _auto_seed_priority_curricula,
            sender=self,
            dispatch_uid="vocational.auto_seed_priority_curricula",
        )