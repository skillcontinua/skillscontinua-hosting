# C:\hosting\skillscontinua_hosting\partnerships\templatetags\partnership_i18n.py
import json
import re
from pathlib import Path

from django import template
from django.conf import settings
from django.utils import translation

register = template.Library()

SUPPORTED_PARTNER_LANGS = [
    ("en", "English"),
    ("fr", "Français"),
    ("es", "Español"),
    ("pt", "Português"),
    ("sw", "Kiswahili"),
    ("ar", "العربية"),
    ("ig", "Igbo"),
]
VALID_LANG_CODES = {code for code, _ in SUPPORTED_PARTNER_LANGS}

_CACHE = None
_DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "offline_translations.json"


def _get_translations() -> dict:
    global _CACHE
    if _CACHE is None:
        if _DATA_FILE.exists():
            try:
                _CACHE = json.loads(_DATA_FILE.read_text(encoding="utf-8"))
            except Exception:
                _CACHE = {}
        else:
            _CACHE = {}
    return _CACHE


def resolve_active_lang(request) -> str:
    requested = (request.GET.get("lang") or "").split("-")[0].lower().strip()
    if requested in VALID_LANG_CODES:
        lang = requested
    else:
        lang = "en"
        for candidate in (
            request.session.get("partnerships_lang"),
            request.COOKIES.get(settings.LANGUAGE_COOKIE_NAME),
            request.COOKIES.get("django_language"),
            translation.get_language(),
        ):
            if candidate:
                code = str(candidate).split("-")[0].lower().strip()
                if code in VALID_LANG_CODES:
                    lang = code
                    break

    request.session["partnerships_lang"] = lang
    request.LANGUAGE_CODE = lang
    translation.activate(lang)
    return lang


def apply_lang_cookie(response, lang_code: str):
    response.set_cookie(
        settings.LANGUAGE_COOKIE_NAME,
        lang_code,
        max_age=365 * 24 * 60 * 60,
        samesite="Lax",
    )
    return response


def translate_text(text: str, lang_code: str | None = None) -> str:
    if text is None:
        return ""
    raw_text = str(text)
    if not raw_text.strip():
        return raw_text

    raw_lang = lang_code or translation.get_language() or "en"
    lang = str(raw_lang).split("-")[0].lower().strip()
    if lang == "en":
        return raw_text

    catalog = _get_translations()
    lang_map = catalog.get(lang)
    if not isinstance(lang_map, dict):
        return raw_text

    if raw_text in lang_map:
        return lang_map[raw_text]

    stripped = raw_text.strip()
    if stripped in lang_map:
        return lang_map[stripped]

    normalized = re.sub(r"\s+", " ", stripped)
    if normalized in lang_map:
        return lang_map[normalized]

    return raw_text


@register.simple_tag
def ptrans(text: str, lang_code: str | None = None) -> str:
    return translate_text(text, lang_code)


@register.filter(name="ptrans")
def ptrans_filter(text: str, lang_code: str | None = None) -> str:
    return translate_text(text, lang_code)