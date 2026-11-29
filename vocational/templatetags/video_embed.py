# File path: C:\hosting\skillscontinua_hosting\vocational\templatetags\video_embed.py
"""
Template filters for turning video URLs into embeddable iframe sources.

Supported:
  - YouTube (watch?v=, youtu.be/, shorts/, embed/)
  - Vimeo (vimeo.com/<id>)

Unsupported URLs pass through unchanged; the template falls back to a
plain "Open video" link so nothing breaks if the URL is unrecognised.
"""
import re

from django import template

register = template.Library()


_YOUTUBE_PATTERNS = [
    # https://www.youtube.com/watch?v=VIDEO_ID
    re.compile(r"(?:youtube\.com/watch\?(?:.*&)?v=)([A-Za-z0-9_-]{11})"),
    # https://youtu.be/VIDEO_ID
    re.compile(r"(?:youtu\.be/)([A-Za-z0-9_-]{11})"),
    # https://www.youtube.com/shorts/VIDEO_ID
    re.compile(r"(?:youtube\.com/shorts/)([A-Za-z0-9_-]{11})"),
    # https://www.youtube.com/embed/VIDEO_ID  (already embed form)
    re.compile(r"(?:youtube\.com/embed/)([A-Za-z0-9_-]{11})"),
]

_VIMEO_PATTERN = re.compile(r"vimeo\.com/(?:video/)?(\d+)")


def _youtube_id(url: str) -> str:
    for pattern in _YOUTUBE_PATTERNS:
        match = pattern.search(url)
        if match:
            return match.group(1)
    return ""


def _vimeo_id(url: str) -> str:
    match = _VIMEO_PATTERN.search(url)
    if match:
        return match.group(1)
    return ""


@register.filter
def video_embed_url(url):
    """
    Turn a YouTube/Vimeo URL into an embed URL suitable for <iframe src>.

    Returns "" if the URL is not recognised. The template uses this to decide
    whether to render an <iframe> or a plain <a href> fallback.
    """
    if not url:
        return ""

    url = str(url).strip()

    yt = _youtube_id(url)
    if yt:
        return f"https://www.youtube.com/embed/{yt}"

    vimeo = _vimeo_id(url)
    if vimeo:
        return f"https://player.vimeo.com/video/{vimeo}"

    return ""