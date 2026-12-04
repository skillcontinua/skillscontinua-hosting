# C:\hosting\skillscontinua_hosting\andragogy\management\commands\translate_andragogy_content.py
"""
Translate existing Andragogy course content into all non-source languages.

Usage:
    python manage.py translate_andragogy_content
    python manage.py translate_andragogy_content --force
    python manage.py translate_andragogy_content --langs fr,ar
    python manage.py translate_andragogy_content --sleep 2.0

Requires:
    pip install deep-translator
"""

import json
import time
from pathlib import Path

from django.core.management.base import BaseCommand

from andragogy.models import AndragogicCourse     # ← changed

try:
    from deep_translator import GoogleTranslator
except ImportError:
    GoogleTranslator = None


FIELDS = (
    "title",
    "pillar",
    "description",
    "credential_awarded",
    "required_tools",
    "safety_guidelines",
    "field_tips_summary",
    "course_glossary_overview",
)

DEFAULT_TARGET_LANGS = ("fr", "ar", "sw", "ig", "es", "pt")

CACHE_PATH = Path(__file__).resolve().parents[2] / "data" / "offline_translations.json"

CACHE_FLUSH_EVERY = 25
DEFAULT_SLEEP_SECONDS = 1.5
ERROR_BACKOFF_SECONDS = 15.0


class Command(BaseCommand):
    help = "Translate Andragogy course content into all non-source languages."     # ← changed

    def add_arguments(self, parser):
        parser.add_argument("--langs", default=",".join(DEFAULT_TARGET_LANGS))
        parser.add_argument("--force", action="store_true")
        parser.add_argument("--sleep", type=float, default=DEFAULT_SLEEP_SECONDS)

    def handle(self, *args, **options):
        if GoogleTranslator is None:
            self.stderr.write(self.style.ERROR(
                "deep-translator is not installed. Run: pip install deep-translator"
            ))
            return

        target_langs = [c.strip() for c in options["langs"].split(",") if c.strip()]
        force = options["force"]
        sleep_seconds = max(0.0, float(options["sleep"]))

        cache = self._load_cache()
        translators = {lang: GoogleTranslator(source="en", target=lang) for lang in target_langs}
        counts = {"translated": 0, "skipped": 0, "failed": 0}
        state = {"new_since_flush": 0}

        self.stdout.write(self.style.NOTICE(
            f"Andragogy: langs={target_langs} sleep={sleep_seconds}s "
            f"force={force} cached={len(cache)}"
        ))

        try:
            for course in AndragogicCourse.objects.all():     # ← changed
                for field in FIELDS:
                    source = (getattr(course, field) or "").strip()
                    if not source:
                        continue
                    for lang in target_langs:
                        col = f"{field}_{lang}"
                        current = (getattr(course, col, "") or "").strip()
                        if current and not force:
                            counts["skipped"] += 1
                            continue
                        translated = self._translate_cached(
                            source, lang, translators, cache, counts,
                            sleep_seconds, state,
                        )
                        if translated:
                            setattr(course, col, translated)
                            counts["translated"] += 1
                course.save()
                self.stdout.write(
                    f"  Course: {course.pk} ({course.title[:50]})   "
                    f"[T:{counts['translated']} S:{counts['skipped']} "
                    f"F:{counts['failed']} cache:{len(cache)}]"
                )
        except KeyboardInterrupt:
            self._save_cache(cache)
            self.stdout.write(self.style.WARNING(
                f"\nInterrupted. translated={counts['translated']} "
                f"skipped={counts['skipped']} failed={counts['failed']}"
            ))
            self.stdout.write(f"  Cache saved: {CACHE_PATH}")
            self.stdout.write("  Re-run the same command to resume.")
            return

        self._save_cache(cache)
        self.stdout.write(self.style.SUCCESS(
            f"Done. translated={counts['translated']} skipped={counts['skipped']} "
            f"failed={counts['failed']}"
        ))
        self.stdout.write(f"  Cache: {CACHE_PATH}")

    def _load_cache(self):
        if CACHE_PATH.exists():
            try:
                with CACHE_PATH.open("r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                pass
        return {}

    def _save_cache(self, cache):
        CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        tmp = CACHE_PATH.with_suffix(".json.tmp")
        with tmp.open("w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
        tmp.replace(CACHE_PATH)

    def _translate_cached(self, source, lang, translators, cache, counts,
                          sleep_seconds, state):
        key = f"{lang}::{source}"
        if key in cache:
            return cache[key]
        try:
            if sleep_seconds > 0:
                time.sleep(sleep_seconds)
            result = translators[lang].translate(source)
            if not result:
                counts["failed"] += 1
                return ""
            cache[key] = result
            state["new_since_flush"] += 1
            if state["new_since_flush"] >= CACHE_FLUSH_EVERY:
                self._save_cache(cache)
                state["new_since_flush"] = 0
            return result
        except Exception as exc:
                    if "TooManyRequests" in str(type(exc).__name__) or "TooManyRequests" in str(exc):
                        self._rate_limited = getattr(self, "_rate_limited", 0) + 1
                        if self._rate_limited >= 3:
                            self.stdout.write(self.style.WARNING("Rate-limited by free translator endpoint; saving cache and exiting cleanly."))
                            cache_path.parent.mkdir(parents=True, exist_ok=True)
                            cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")
                            return
            counts["failed"] += 1
            self.stderr.write(self.style.WARNING(
                f"  translate failed [{lang}] ({type(exc).__name__}): {source[:60]}"
            ))
            if sleep_seconds > 0:
                time.sleep(ERROR_BACKOFF_SECONDS)
            return ""