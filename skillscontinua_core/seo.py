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
    ("/sitemap/", "0.8", "weekly"),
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


def html_sitemap_view(request):
    from django.shortcuts import render
    from django.utils.translation import get_language
    from vocational.models import TradeCategory, TradeCourse
    from articulation.models import ArticulationCourse
    from partnerships.models import TrainingHub

    active_lang = get_language() or "en"
    frameworks = [
        {"name": "Pedagogy — Foundational & School Readiness", "url": _safe_reverse("pedagogy:home") or "/pedagogy/", "desc": "Structured K-12 & foundational skill pathways with cohort voucher support."},
        {"name": "Andragogy — Adult & Workforce Reskilling", "url": _safe_reverse("andragogy:home") or "/andragogy/", "desc": "Practical self-directed vocational upskilling for adult learners and tradespeople."},
        {"name": "Heutagogy — Self-Determined Mastery & R&D", "url": _safe_reverse("heutagogy:home") or "/heutagogy/", "desc": "Autonomous inquiry, capstone innovation, and mastery portfolios."},
        {"name": "Cybergogy — Digital & Remote Lab Fluency", "url": _safe_reverse("cybergogy:home") or "/cybergogy/", "desc": "Interactive online/offline digital literacy, cloud tools, and cyber hygiene."},
    ]
    all_trade_courses = list(TradeCourse.objects.select_related("category").all().order_by("title"))
    cat_map = {}
    uncategorized_courses = []
    for c in all_trade_courses:
        if c.category_id:
            cat_map.setdefault(c.category_id, {"category": c.category, "courses": []})["courses"].append(c)
        else:
            uncategorized_courses.append(c)
    category_groups = sorted(cat_map.values(), key=lambda g: g["category"].name)
    articulation_courses = ArticulationCourse.objects.all().order_by("title")
    training_hubs = TrainingHub.objects.all().order_by("name")

    context = {
        "active_lang": active_lang,
        "frameworks": frameworks,
        "category_groups": category_groups,
        "uncategorized_courses": uncategorized_courses,
        "articulation_courses": articulation_courses,
        "training_hubs": training_hubs,
        "total_courses": len(all_trade_courses) + articulation_courses.count(),
    }
    return render(request, "core/sitemap.html", context)


def submit_visitor_feedback_view(request):
    from django.contrib import messages
    from django.shortcuts import redirect
    from django.utils.translation import get_language
    from core.models import VisitorFeedback

    next_url = request.POST.get("next") or request.META.get("HTTP_REFERER") or "/"
    if not next_url.startswith("/"):
        next_url = "/"

    if request.method == "POST":
        msg = (request.POST.get("message") or "").strip()
        if len(msg) < 3:
            messages.error(request, "Please enter a brief comment, suggestion, or critique before submitting.")
            return redirect(next_url)

        fb_type = request.POST.get("feedback_type") or "opinion"
        valid_types = {c[0] for c in VisitorFeedback.FEEDBACK_TYPE_CHOICES}
        if fb_type not in valid_types:
            fb_type = "opinion"

        try:
            rating = max(1, min(5, int(request.POST.get("rating") or 5)))
        except ValueError:
            rating = 5

        VisitorFeedback.objects.create(
            feedback_type=fb_type,
            visitor_name=(request.POST.get("visitor_name") or "").strip()[:120],
            visitor_email=(request.POST.get("visitor_email") or "").strip()[:254],
            page_path=(request.POST.get("page_path") or next_url)[:500],
            page_title=(request.POST.get("page_title") or "")[:255],
            language_code=(request.POST.get("language_code") or get_language() or "en")[:10],
            rating=rating,
            message=msg[:4000],
        )
        messages.success(request, "Thank you! Your feedback and input have been recorded for curriculum and platform review.")
    return redirect(next_url)
