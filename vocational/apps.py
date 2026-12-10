from django.apps import AppConfig
from django.db.models.signals import post_migrate


def _auto_seed_priority_curricula(sender, **kwargs):
    if kwargs.get("using", "default") != "default":
        return
    try:
        from django.core.management import call_command
        from vocational.models import TradeCourse

        checks = [
            ("workstation-server-hardware-tier-1-foundation", "seed_workstation_server_hardware"),
            ("workshop-instructor-tier-1-foundation", "seed_workshop_instructor_methodology"),
            ("flywheel-energy-storage-basics-t1", "seed_flywheel_energy_storage"),
            ("heavy-earth-moving-foundation-t1", "seed_heavy_earth_moving"),
        ]
        for slug, cmd_name in checks:
            if not TradeCourse.objects.filter(slug=slug).exists():
                call_command(cmd_name)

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