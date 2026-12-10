from django.apps import AppConfig
from django.db.models.signals import post_migrate


def _auto_seed_priority_curricula(sender, **kwargs):
    if kwargs.get("using", "default") != "default":
        return
    try:
        from django.core.management import call_command
        from vocational.models import TradeCourse

        if not TradeCourse.objects.filter(slug="workstation-server-hardware-tier-1-foundation").exists():
            call_command("seed_workstation_server_hardware")
        if not TradeCourse.objects.filter(slug="workshop-instructor-tier-1-foundation").exists():
            call_command("seed_workshop_instructor_methodology")

        call_command("seed_flywheel_energy_storage")
        call_command("seed_heavy_earth_moving")
        call_command("enforce_course_native_standards")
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