import os
import sys
import threading
from django.apps import AppConfig
from django.db.models.signals import post_migrate

_SEED_RAN_THIS_PROCESS = False


def _run_idempotent_seeders():
    global _SEED_RAN_THIS_PROCESS
    if _SEED_RAN_THIS_PROCESS:
        return
    _SEED_RAN_THIS_PROCESS = True
    try:
        from django.core.management import call_command
        from vocational.models import TradeCourse

        if not TradeCourse.objects.filter(slug="workstation-server-hardware-tier-1-foundation").exists():
            call_command("seed_workstation_server_hardware")
        if not TradeCourse.objects.filter(slug="workshop-instructor-tier-1-foundation").exists():
            call_command("seed_workshop_instructor_methodology")

        call_command("seed_flywheel_energy_storage")
        call_command("seed_heavy_earth_moving")
        call_command("seed_windows_basic_digital_readiness")
        call_command("seed_digital_bookkeeping_pos")
        call_command("seed_solar_pv_offgrid")
        call_command("seed_smartphone_repair")
        call_command("seed_small_engine_generator")
        call_command("enforce_course_native_standards")
        call_command("populate_partnerships_translations")
        call_command("enrich_glossaries")
    except Exception as exc:
        import traceback
        print(f"[SEED_ERROR] {exc}", file=sys.stderr, flush=True)
        traceback.print_exc(file=sys.stderr)
        _SEED_RAN_THIS_PROCESS = False


def _auto_seed_on_migrate(sender, **kwargs):
    if kwargs.get("using", "default") != "default":
        return
    _run_idempotent_seeders()


class VocationalConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "vocational"

    def ready(self):
        post_migrate.connect(
            _auto_seed_on_migrate,
            dispatch_uid="vocational.auto_seed_priority_curricula_global",
        )
        # Also trigger idempotent DB sync once when Gunicorn boots on Render
        cmdline = " ".join(sys.argv).lower() if sys.argv else ""
        if ("gunicorn" in cmdline or os.environ.get("RENDER")) and not _SEED_RAN_THIS_PROCESS:
            t = threading.Timer(5.0, _run_idempotent_seeders)
            t.daemon = True
            t.start()