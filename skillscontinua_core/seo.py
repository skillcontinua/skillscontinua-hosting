from xml.sax.saxutils import escape
from django.conf import settings
from django.http import HttpResponse
from django.urls import reverse
from django.utils import translation

BASE_URL = "https://skillscontinua.com"
NL = chr(10)

LOCALIZED_ROUTE_NAMES = [
    ("core:home", "1.0", "weekly"),
    ("vocational:course_list", "0.9", "weekly"),
    ("vocational:career_pathway", "0.8", "weekly"),
    ("articulation:home", "0.9", "weekly"),
    ("articulation:pricing", "0.8", "weekly"),
    ("pedagogy:home", "0.8", "weekly"),
    ("andragogy:home", "0.8", "weekly"),
    ("heutagogy:home", "0.8", "weekly"),
    ("cybergogy:home", "0.8", "weekly"),
]

STATIC_GLOBAL_PATHS = [
    ("/partners/", "0.9", "weekly"),
    ("/partners/roadmap/", "0.8", "weekly"),
]


def _safe_reverse(name, kwargs=None):
    try:
        return reverse(name, kwargs=kwargs)
    except Exception:
        return None


def _url_node(path, priority="0.7", changefreq="weekly", alternates=None):
    loc = f"{BASE_URL}{path}"
    lines = [
        "  <url>",
        f"    <loc>{escape(loc)}</loc>",
        f"    <changefreq>{changefreq}</changefreq>",
        f"    <priority>{priority}</priority>",
    ]
    if alternates:
        for lang_code, alt_path in alternates:
            lines.append(
                f'    <xhtml:link rel="alternate" hreflang="{escape(lang_code)}" href="{escape(BASE_URL + alt_path)}" />'
            )
    lines.append("  </url>")
    return NL.join(lines)


def sitemap_xml_view(request):
    lang_codes = [code for code, _ in getattr(settings, "LANGUAGES", [("en", "English")])]
    nodes = []

    for path, priority, changefreq in STATIC_GLOBAL_PATHS:
        nodes.append(_url_node(path, priority=priority, changefreq=changefreq))

    for route_name, priority, changefreq in LOCALIZED_ROUTE_NAMES:
        alternates = []
        for lang in lang_codes:
            with translation.override(lang):
                resolved = _safe_reverse(route_name)
                if resolved:
                    alternates.append((lang, resolved))
        for _, alt_path in alternates:
            nodes.append(_url_node(alt_path, priority=priority, changefreq=changefreq, alternates=alternates))

    try:
        from vocational.models import TradeCourse
        for course in TradeCourse.objects.all():
            alternates = []
            for lang in lang_codes:
                with translation.override(lang):
                    resolved = _safe_reverse("vocational:course_detail", {"slug": course.slug})
                    if resolved:
                        alternates.append((lang, resolved))
            for _, alt_path in alternates:
                nodes.append(_url_node(alt_path, priority="0.8", changefreq="weekly", alternates=alternates))
    except Exception:
        pass

    try:
        from articulation.models import ArticulationCourse
        for course in ArticulationCourse.objects.all():
            alternates = []
            for lang in lang_codes:
                with translation.override(lang):
                    resolved = _safe_reverse("articulation:course_detail", {"slug": course.slug})
                    if resolved:
                        alternates.append((lang, resolved))
            for _, alt_path in alternates:
                nodes.append(_url_node(alt_path, priority="0.8", changefreq="weekly", alternates=alternates))
    except Exception:
        pass

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>' + NL +
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"' + NL +
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">' + NL +
        NL.join(nodes) +
        NL + '</urlset>' + NL
    )
    return HttpResponse(xml, content_type="application/xml; charset=utf-8")


def robots_txt_view(request):
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "Disallow: /accounts/",
        "Disallow: /commerce/",
        "Disallow: /partners/conversion-telemetry/",
        "Disallow: /partners/prospectus/sync/",
        "Disallow: /articulation/webhook/",
        "Disallow: /articulation/payment/",
        "",
        f"Sitemap: {BASE_URL}/sitemap.xml",
    ]
    return HttpResponse(NL.join(lines) + NL, content_type="text/plain; charset=utf-8")
