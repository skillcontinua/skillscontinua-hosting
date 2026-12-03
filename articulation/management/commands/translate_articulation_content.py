# C:\hosting\skillscontinua_hosting\articulation\management\commands\translate_articulation_content.py
"""
Translate existing Articulation content into all non-source languages.

Usage:
    python manage.py translate_articulation_content
    python manage.py translate_articulation_content --force              # re-translate even if column is filled
    python manage.py translate_articulation_content --langs fr,ar        # only some languages
    python manage.py translate_articulation_content --sleep 2.0          # slower (safer against Google throttling)

Requires:
    pip install deep-translator

Behaviour:
    - Reads every ArticulationCourse / ArticulationModule / ArticulationLesson row
    - For each translatable field and each target language, if the target
      column (e.g. title_fr) is empty, translate the source value and save.
    - Results are cached in articulation/data/offline_translations.json so
      re-runs are instant and Google Translate is not hit twice for the same
      (field, source_text, lang) triple.
    - Cache is flushed to disk every 25 new translations and on Ctrl+C, so
      killing the process mid-run does not lose progress.
    - A 1.2s sleep between API calls keeps us under Google's free-tier rate
      limit (~50 req/min). Use --sleep to tune.
"""

import json
import time
from pathlib import Path

from django.core.management.base import BaseCommand

from articulation.models import (
    ArticulationCourse,
    ArticulationModule,
    ArticulationLesson,
)

try:
    from deep_translator import GoogleTranslator
except ImportError:  # pragma: no cover
    GoogleTranslator = None


COURSE_FIELDS = (
    "title",
    "pillar",
    "description",
    "communication_focus",
    "credential_awarded",
    "required_tools",
    "safety_guidelines",
    "field_tips_summary",
    "course_glossary_overview",
)

MODULE_FIELDS = (
    "title",
    "summary",
)

LESSON_FIELDS = (
    "title",
    "learning_objectives",
    "why_it_matters",
    "core_explanation",
    "step_by_step_guide",
    "safety_and_traps",
    "real_life_scenario",
    "practice_activity",
    "speaking_exercise",
    "reflection_prompt",
    "checkpoint_questions",
)

DEFAULT_TARGET_LANGS = ("fr", "ar", "sw", "ig", "es", "pt")

CACHE_PATH = Path(__file__).resolve().parents[2] / "data" / "offline_translations.json"

CACHE_FLUSH_EVERY = 25          # write cache to disk every N new translations
DEFAULT_SLEEP_SECONDS = 1.2     # ~50 req/min — under Google free-tier limit
ERROR_BACKOFF_SECONDS = 5.0


class Command(BaseCommand):
    help = "Translate Articulation course / module / lesson content into all non-source languages."

    def add_arguments(self, parser):
        parser.add_argument(
            "--langs",
            default=",".join(DEFAULT_TARGET_LANGS),
            help="Comma-separated list of target language codes (default: fr,ar,sw,ig,es,pt)",
        )
        parser.add_argument(
            "--force",
            action="store_true",
            help="Re-translate even if the target column is already populated.",
        )
        parser.add_argument(
            "--sleep",
            type=float,
            default=DEFAULT_SLEEP_SECONDS,
            help=f"Seconds to sleep between API calls (default: {DEFAULT_SLEEP_SECONDS}).",
        )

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
        # Per-run state for incremental cache flush
        state = {"new_since_flush": 0, "consecutive_429": 0, "abort_429": False}

        self.stdout.write(self.style.NOTICE(
            f"Starting translation: langs={target_langs}  sleep={sleep_seconds}s  "
            f"force={force}  cached_entries={len(cache)}"
        ))

        try:
            # ---------- Courses ----------
            for course in ArticulationCourse.objects.all():
                for field in COURSE_FIELDS:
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
                self._progress(f"  Course: {course.slug}  ({course.title[:50]})", counts, len(cache))

            # ---------- Modules ----------
            for module in ArticulationModule.objects.select_related("course").all():
                for field in MODULE_FIELDS:
                    source = (getattr(module, field) or "").strip()
                    if not source:
                        continue
                    for lang in target_langs:
                        col = f"{field}_{lang}"
                        current = (getattr(module, col, "") or "").strip()
                        if current and not force:
                            counts["skipped"] += 1
                            continue
                        translated = self._translate_cached(
                            source, lang, translators, cache, counts,
                            sleep_seconds, state,
                        )
                        if translated:
                            setattr(module, col, translated)
                            counts["translated"] += 1
                module.save()
                self._progress(
                    f"    Module: order {module.order}  ({module.title[:50]})",
                    counts, len(cache),
                )

            # ---------- Lessons ----------
            for lesson in ArticulationLesson.objects.select_related("module").all():
                for field in LESSON_FIELDS:
                    source = (getattr(lesson, field) or "").strip()
                    if not source:
                        continue
                    for lang in target_langs:
                        col = f"{field}_{lang}"
                        current = (getattr(lesson, col, "") or "").strip()
                        if current and not force:
                            counts["skipped"] += 1
                            continue
                        translated = self._translate_cached(
                            source, lang, translators, cache, counts,
                            sleep_seconds, state,
                        )
                        if translated:
                            setattr(lesson, col, translated)
                            counts["translated"] += 1
                lesson.save()
                self._progress(
                    f"      Lesson: order {lesson.order}  ({lesson.title[:55]})",
                    counts, len(cache),
                )

        except KeyboardInterrupt:
            self._save_cache(cache)
            self.stdout.write(self.style.WARNING(
                "\n\nInterrupted by user (Ctrl+C)."
            ))
            self.stdout.write(
                f"  Progress saved to cache: {CACHE_PATH}"
            )
            self.stdout.write(
                f"  counts: translated={counts['translated']}  "
                f"skipped={counts['skipped']}  failed={counts['failed']}"
            )
            self.stdout.write(
                "  Re-run the same command to resume from where you stopped."
            )
            return

        # Final cache flush
        self._save_cache(cache)

        self.stdout.write(self.style.SUCCESS(
            f"\nDone. translated={counts['translated']}  "
            f"skipped={counts['skipped']}  failed={counts['failed']}"
        ))
        self.stdout.write(f"  Cache: {CACHE_PATH}")

    # ------------------------------------------------------------------ helpers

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
        # Atomic replace so a crash mid-write doesn't corrupt the cache
        tmp.replace(CACHE_PATH)

    def _progress(self, label, counts, cache_size):
        self.stdout.write(
            f"{label}   "
            f"[T:{counts['translated']} S:{counts['skipped']} F:{counts['failed']} "
            f"cache:{cache_size}]"
        )

    def _translate_cached(self, source, lang, translators, cache, counts,
                          sleep_seconds, state):
        key = f"{lang}::{source}"
        if key in cache:
            return cache[key]
        if state.get('abort_429'):
            return ''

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
            counts["failed"] += 1
            if "TooManyRequests" in type(exc).__name__ or "429" in str(exc):
                state["consecutive_429"] = state.get("consecutive_429", 0) + 1
                if state["consecutive_429"] >= 6:
                    state["abort_429"] = True
            else:
                state["consecutive_429"] = 0
            self.stderr.write(
                self.style.WARNING(
                    f"  translate failed [{lang}] ({type(exc).__name__}): {source[:60]}"
                )
            )
            if sleep_seconds > 0:
                time.sleep(ERROR_BACKOFF_SECONDS)
            return ""
