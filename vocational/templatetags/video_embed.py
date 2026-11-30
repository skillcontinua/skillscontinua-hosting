import html
import re

from django import template
from django.utils.safestring import mark_safe

register = template.Library()


_YOUTUBE_PATTERNS = [
    re.compile(r"(?:youtube\.com/watch\?(?:.*&)?v=)([A-Za-z0-9_-]{11})"),
    re.compile(r"(?:youtu\.be/)([A-Za-z0-9_-]{11})"),
    re.compile(r"(?:youtube\.com/shorts/)([A-Za-z0-9_-]{11})"),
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


def _is_separator_row(line: str) -> bool:
    stripped = line.strip().strip("|").strip()
    if not stripped:
        return False
    parts = [p.strip() for p in stripped.split("|")]
    return all(parts) and all(re.fullmatch(r"[-+=:]+", p) for p in parts)


def _split_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


@register.filter
def render_tech_content(text):
    if not text:
        return ""

    lines = str(text).splitlines()
    chunks = []
    prose_buf = []
    table_buf = []

    def flush_prose():
        if prose_buf:
            escaped = html.escape("\n".join(prose_buf))
            chunks.append(f'<div class="tech-prose-block mb-3">{escaped}</div>')
            prose_buf.clear()

    def flush_table():
        if not table_buf:
            return
        rows = [_split_row(r) for r in table_buf if not _is_separator_row(r)]
        table_buf.clear()
        if not rows:
            return
        header = rows[0]
        body = rows[1:] if len(rows) > 1 else []
        th_html = "".join(f"<th>{html.escape(c)}</th>" for c in header)
        tr_body = []
        for r in body:
            tds = "".join(f"<td>{html.escape(c)}</td>" for c in r)
            tr_body.append(f"<tr>{tds}</tr>")
        tbody_html = "".join(tr_body)
        chunks.append(
            '<div class="table-responsive my-3">'
            '<table class="table table-bordered table-striped table-sm align-middle bg-white mb-0">'
            f'<thead class="table-dark"><tr>{th_html}</tr></thead>'
            f'<tbody>{tbody_html}</tbody>'
            '</table></div>'
        )

    for line in lines:
        if "|" in line and len(_split_row(line)) >= 2:
            flush_prose()
            table_buf.append(line)
        else:
            flush_table()
            prose_buf.append(line)

    flush_prose()
    flush_table()
    return mark_safe("".join(chunks))
