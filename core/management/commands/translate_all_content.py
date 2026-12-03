# C:\hosting\skillscontinua_hosting\core\management\commands\translate_all_content.py
"""
Sequentially translate every SkillsContinua app's content.

Usage:
    python manage.py translate_all_content
    python manage.py translate_all_content --apps articulation,pedagogy
    python manage.py translate_all_content --skip-missing
    python manage.py translate_all_content --between-sleep 300

Behaviour:
    - Runs each app's translate_<app>_content command one at a time.
    - Between apps, sleeps (default 120s) so Google's IP-level rate limit has
      time to reset.
    - If an app's command is missing, it is skipped (with --skip-missing) or
      logged as failed.
    - Ctrl+C during a between-app sleep exits cleanly with a summary.
"""

import time

from django.core.management import call_command
from django.core.management.base import BaseCommand


APPS = (
    "articulation",
    "pedagogy",
    "andragogy",
    "heutagogy",
    "cybergogy",
    "village",
    "vocational",
)

BETWEEN_APPS_SLEEP_SECONDS = 120


class Command(BaseCommand):
    help = "Translate every app's content sequentially. Safe — no parallel throttling."

    def add_arguments(self, parser):
        parser.add_argument(
            "--apps",
            default=",".join(APPS),
            help="Comma-separated list of apps to translate (default: all).",
        )
        parser.add_argument(
            "--skip-missing",
            action="store_true",
            help="Silently skip apps whose translate_<app>_content command does not exist.",
        )
        parser.add_argument(
            "--between-sleep",
            type=float,
            default=BETWEEN_APPS_SLEEP_SECONDS,
            help=f"Seconds to sleep between apps (default: {BETWEEN_APPS_SLEEP_SECONDS}).",
        )

    def handle(self, *args, **options):
        apps = [a.strip() for a in options["apps"].split(",") if a.strip()]
        skip_missing = options["skip_missing"]
        between_sleep = max(0.0, float(options["between_sleep"]))

        results = []

        try:
            for idx, app in enumerate(apps):
                command_name = f"translate_{app}_content"
                self.stdout.write(self.style.NOTICE(f"\n{'=' * 60}"))
                self.stdout.write(self.style.NOTICE(f"=== [{idx + 1}/{len(apps)}] {app} ==="))
                self.stdout.write(self.style.NOTICE(f"{'=' * 60}\n"))

                try:
                    call_command(command_name)
                    results.append((app, "ok", ""))
                except Exception as exc:
                    msg = f"{type(exc).__name__}: {exc}"
                    if skip_missing and "Unknown command" in msg:
                        self.stdout.write(self.style.WARNING(
                            f"  skipping (command {command_name!r} not found)"
                        ))
                        results.append((app, "skipped", msg))
                    else:
                        self.stderr.write(self.style.ERROR(f"  {app} failed: {msg}"))
                        results.append((app, "failed", msg))

                # Cool-off between apps so Google's IP-level rate limit resets
                if idx < len(apps) - 1 and between_sleep > 0:
                    self.stdout.write(self.style.NOTICE(
                        f"\nSleeping {between_sleep}s before the next app "
                        f"(Ctrl+C to abort cleanly)...\n"
                    ))
                    time.sleep(between_sleep)
        except KeyboardInterrupt:
            self.stdout.write(self.style.WARNING(
                "\n\nInterrupted by user. Exiting cleanly."
            ))
            self._print_summary(results)
            return

        self._print_summary(results)

    def _print_summary(self, results):
        self.stdout.write(self.style.NOTICE(f"\n{'=' * 60}"))
        self.stdout.write(self.style.NOTICE("=== Summary ==="))
        if not results:
            self.stdout.write(self.style.WARNING("  (no apps processed)"))
        for app, status, msg in results:
            icon = {"ok": "✓", "skipped": "–", "failed": "✗"}.get(status, "?")
            line = f"  {icon} {app}: {status}"
            if status == "failed" and msg:
                line += f"  ({msg})"
            if status == "failed":
                self.stderr.write(self.style.ERROR(line))
            elif status == "skipped":
                self.stdout.write(self.style.WARNING(line))
            else:
                self.stdout.write(self.style.SUCCESS(line))
        self.stdout.write(self.style.NOTICE(f"{'=' * 60}"))