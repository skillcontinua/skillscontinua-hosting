# C:\hosting\skillscontinua_hosting\partnerships\templatetags\partnership_i18n.py
import json
from pathlib import Path

from django import template
from django.utils import translation

register = template.Library()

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


def translate_text(text: str, lang_code: str | None = None) -> str:
    if not text:
        return ""
    raw_lang = lang_code or translation.get_language() or "en"
    lang = raw_lang.split("-")[0].lower().strip()
    if lang == "en":
        return text
    catalog = _get_translations()
    lang_map = catalog.get(lang)
    if not isinstance(lang_map, dict):
        return text
    return lang_map.get(text, text)


@register.simple_tag
def ptrans(text: str, lang_code: str | None = None) -> str:
    return translate_text(text, lang_code)


@register.filter(name="ptrans")
def ptrans_filter(text: str, lang_code: str | None = None) -> str:
    return translate_text(text, lang_code)