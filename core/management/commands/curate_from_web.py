import re
import urllib.request
from html.parser import HTMLParser

from django.core.management.base import BaseCommand
from django.db import transaction

from vocational.models import TradeCourse, TradeLesson
from assessments.models import Quiz, Question


class _CleanTextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self._skip = False
        self.chunks = []

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "nav", "footer", "header", "aside", "noscript"}:
            self._skip = True

    def handle_endtag(self, tag):
        if tag in {"script", "style", "nav", "footer", "header", "aside", "noscript"}:
            self._skip = False
        elif tag in {"p", "h1", "h2", "h3", "h4", "li", "tr", "div"}:
            self.chunks.append("\n")

    def handle_data(self, data):
        if not self._skip:
            txt = " ".join(data.split())
            if txt:
                self.chunks.append(txt)


class Command(BaseCommand):
    help = "Fetches open web educational/technical reference content from a URL and adapts it into a Skillscontinua 4-Card course."

    def add_arguments(self, parser):
        parser.add_argument("--course", required=True, help="Target TradeCourse slug (or partial title match)")
        parser.add_argument("--url", required=True, help="Public reference URL to parse and adapt")
        parser.add_argument("--card", type=int, default=1, help="Target Card number (1-4) to enrich (default: 1)")

    def handle(self, *args, **options):
        query = options["course"].strip()
        course = TradeCourse.objects.filter(slug=query).first() or TradeCourse.objects.filter(title__icontains=query).first()
        if not course:
            self.stderr.write(f"No TradeCourse found matching '{query}'.")
            return

        url = options["url"].strip()
        self.stdout.write(f"Fetching reference content from {url} for '{course.title}'...")
        req = urllib.request.Request(url, headers={"User-Agent": "SkillscontinuaCurriculumCurator/1.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw_html = resp.read().decode("utf-8", errors="ignore")

        parser = _CleanTextExtractor()
        parser.feed(raw_html)
        lines = [ln.strip() for ln in "".join(parser.chunks).splitlines() if len(ln.strip()) >= 35]
        # Deduplicate noisy boilerplate lines
        seen = set()
        clean_paras = []
        for ln in lines:
            key = ln.lower()[:80]
            if key not in seen and not any(noise in ln.lower() for noise in ["cookie", "privacy policy", "subscribe", "sign up", "all rights reserved"]):
                seen.add(key)
                clean_paras.append(ln)

        if not clean_paras:
            self.stderr.write("No substantial readable paragraphs extracted from URL.")
            return

        card_num = max(1, min(4, int(options["card"])))
        start_mod = (card_num - 1) * 3 + 1
        end_mod = card_num * 3
        lessons = list(
            TradeLesson.objects.filter(
                module__trade_course=course,
                module__order__gte=start_mod,
                module__order__lte=end_mod,
            ).order_by("module__order", "order")
        )

        # Distribute extracted paragraphs across the 9 lessons of the selected card
        chunk_size = max(1, len(clean_paras) // max(1, len(lessons)))
        with transaction.atomic():
            for idx, les in enumerate(lessons):
                slice_paras = clean_paras[idx * chunk_size : (idx + 1) * chunk_size] or clean_paras[:3]
                curated_notes = "\n\n".join(slice_paras[:5])
                les.core_explanation = (
                    f"Curated Technical Reference ({course.title} — Card {card_num}):\n\n"
                    f"{curated_notes}\n\n"
                    f"Operational Takeaway: Verify baseline measurements first, follow manufacturer tolerances, and confirm load stability before handover."
                )
                les.save(update_fields=["core_explanation"])

        self.stdout.write(
            self.style.SUCCESS(
                f"Curated {len(clean_paras)} reference paragraphs into {len(lessons)} lessons (Card {card_num}) of '{course.title}'."
            )
        )
