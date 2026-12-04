import hashlib
import json
from pathlib import Path

from django.apps import apps
from django.core.management.base import BaseCommand

TARGET_LANGS = ["fr", "ar", "sw", "ig", "es", "pt"]

APP_SPECS = {
    "pedagogy": [
        ("pedagogy", "PedagogicCourse", ["title", "pillar", "description", "credential_awarded"]),
        ("pedagogy", "PedagogicModule", ["title"]),
        ("pedagogy", "PedagogicLesson", [
            "title", "learning_objectives", "why_it_matters", "core_explanation",
            "step_by_step_guide", "safety_and_traps", "real_life_scenario",
            "practice_activity", "checkpoint_questions", "interactive_activity_hint",
        ]),
    ],
    "andragogy": [
        ("andragogy", "AndragogicCourse", ["title", "pillar", "description", "credential_awarded"]),
        ("andragogy", "AndragogicModule", ["title"]),
        ("andragogy", "AndragogicLesson", [
            "title", "learning_objectives", "why_it_matters", "core_explanation",
            "step_by_step_guide", "safety_and_traps", "real_life_scenario",
            "practice_activity", "checkpoint_questions", "local_market_application",
        ]),
    ],
    "heutagogy": [
        ("heutagogy", "HeutagogicCourse", ["title", "pillar", "description", "credential_awarded"]),
        ("heutagogy", "HeutagogicModule", ["title"]),
        ("heutagogy", "HeutagogicLesson", [
            "title", "learning_objectives", "why_it_matters", "core_explanation",
            "step_by_step_guide", "safety_and_traps", "real_life_scenario",
            "practice_activity", "checkpoint_questions", "self_directed_research_prompt",
        ]),
    ],
    "cybergogy": [
        ("cybergogy", "CybergogicCourse", ["title", "pillar", "description", "credential_awarded"]),
        ("cybergogy", "CybergogicModule", ["title"]),
        ("cybergogy", "CybergogicLesson", [
            "title", "learning_objectives", "why_it_matters", "core_explanation",
            "step_by_step_guide", "safety_and_traps", "real_life_scenario",
            "practice_activity", "checkpoint_questions", "code_or_prompt_sandbox",
        ]),
    ],
}


def _cache_key(lang: str, text: str) -> str:
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]
    return f"{lang}:{digest}"


class Command(BaseCommand):
    help = "Instantly hydrates 7-language model fields from offline_translations.json (and optionally fetches uncached strings with --live)."

    def add_arguments(self, parser):
        parser.add_argument("--app", type=str, default="all", help="pedagogy, andragogy, heutagogy, cybergogy, or all")
        parser.add_argument("--live", action="store_true", help="Attempt live API translation for uncached strings (stops cleanly if rate-limited)")

    def handle(self, *args, **options):
        selected = list(APP_SPECS.keys()) if options["app"] == "all" else [options["app"]]
        live = options["live"]

        for app_name in selected:
            cache_path = Path(app_name) / "data" / "offline_translations.json"
            cache = {}
            if cache_path.exists():
                try:
                    cache = json.loads(cache_path.read_text(encoding="utf-8"))
                except Exception:
                    cache = {}

            hydrated = 0
            fallback_en = 0
            fetched = 0
            rate_limited = False

            for app_label, model_name, fields in APP_SPECS[app_name]:
                Model = apps.get_model(app_label, model_name)
                for obj in Model.objects.all():
                    updated_fields = []
                    for field in fields:
                        src = getattr(obj, field, "") or ""
                        if not src.strip():
                            continue
                        for lang in TARGET_LANGS:
                            loc_field = f"{field}_{lang}"
                            if not hasattr(obj, loc_field):
                                continue
                            ck = _cache_key(lang, src)
                            if ck in cache and cache[ck]:
                                if getattr(obj, loc_field) != cache[ck]:
                                    setattr(obj, loc_field, cache[ck])
                                    updated_fields.append(loc_field)
                                hydrated += 1
                            elif live and not rate_limited:
                                try:
                                    from deep_translator import GoogleTranslator
                                    val = GoogleTranslator(source="en", target=lang).translate(src[:4500])
                                    if val:
                                        cache[ck] = val
                                        setattr(obj, loc_field, val)
                                        updated_fields.append(loc_field)
                                        fetched += 1
                                except Exception:
                                    rate_limited = True
                                    if not getattr(obj, loc_field):
                                        setattr(obj, loc_field, src)
                                        updated_fields.append(loc_field)
                                    fallback_en += 1
                            else:
                                if not getattr(obj, loc_field):
                                    setattr(obj, loc_field, src)
                                    updated_fields.append(loc_field)
                                fallback_en += 1
                    if updated_fields:
                        obj.save(update_fields=updated_fields)

            cache_path.parent.mkdir(parents=True, exist_ok=True)
            cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")
            self.stdout.write(
                self.style.SUCCESS(
                    f"{app_name.upper()}: hydrated={hydrated} fetched={fetched} fallback_en={fallback_en} (rate_limited={rate_limited})"
                )
            )
