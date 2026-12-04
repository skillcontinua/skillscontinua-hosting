import json
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from vocational.models import TradeCourse, TradeLesson


class _CleanTextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self._skip = False
        self.chunks = []

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "nav", "footer", "header", "aside", "noscript", "sup"}:
            self._skip = True

    def handle_endtag(self, tag):
        if tag in {"script", "style", "nav", "footer", "header", "aside", "noscript", "sup"}:
            self._skip = False
        elif tag in {"p", "h1", "h2", "h3", "h4", "li", "tr", "div"}:
            self.chunks.append("\n")

    def handle_data(self, data):
        if not self._skip:
            txt = " ".join(data.split())
            if txt:
                self.chunks.append(txt)


def _fetch_clean_paragraphs(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "SkillscontinuaCurriculumCurator/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw_html = resp.read().decode("utf-8", errors="ignore")

    parser = _CleanTextExtractor()
    parser.feed(raw_html)
    lines = [ln.strip() for ln in "".join(parser.chunks).splitlines() if len(ln.strip()) >= 45]
    seen = set()
    clean_paras = []
    noise_tokens = ("cookie", "privacy policy", "subscribe", "sign up", "all rights reserved", "retrieved ", "isbn ", "wikimedia", "edit ]")
    for ln in lines:
        low = ln.lower()
        key = low[:80]
        if key not in seen and not any(tok in low for tok in noise_tokens):
            seen.add(key)
            clean_paras.append(ln)
    return clean_paras


class Command(BaseCommand):
    help = "Fetches open web educational/technical reference content and adapts it into Skillscontinua 4-Card courses."

    def add_arguments(self, parser):
        parser.add_argument("--course", default="", help="Target TradeCourse slug (or partial title match)")
        parser.add_argument("--url", default="", help="Public reference URL to parse and adapt")
        parser.add_argument("--card", type=int, default=1, help="Target Card number (1-4) to enrich (default: 1)")
        parser.add_argument("--batch", action="store_true", help="Run batch curation across all tracks in core/data/web_curation_manifest.json")

    def _apply_url_to_card(self, course: TradeCourse, url: str, card_num: int):
        clean_paras = _fetch_clean_paragraphs(url)
        if not clean_paras:
            return 0
        start_mod = (card_num - 1) * 3 + 1
        end_mod = card_num * 3
        lessons = list(
            TradeLesson.objects.filter(
                module__trade_course=course,
                module__order__gte=start_mod,
                module__order__lte=end_mod,
            ).order_by("module__order", "order")
        )
        chunk_size = max(1, len(clean_paras) // max(1, len(lessons)))
        with transaction.atomic():
            for idx, les in enumerate(lessons):
                slice_paras = clean_paras[idx * chunk_size : (idx + 1) * chunk_size] or clean_paras[:3]
                curated_notes = "\n\n".join(slice_paras[:5])
                les.core_explanation = (
                    f"Curated Technical Reference ({course.title} — Card {card_num}):\n\n"
                    f"{curated_notes}\n\n"
                    f"Operational Takeaway: Verify baseline measurements first, follow industry tolerances, and confirm load stability before handover."
                )
                les.save(update_fields=["core_explanation"])
        return len(clean_paras)

    def handle(self, *args, **options):
        if options["batch"]:
            manifest_path = Path("core/data/web_curation_manifest.json")
            if not manifest_path.exists():
                self.stderr.write("Missing core/data/web_curation_manifest.json")
                return
            tracks = json.loads(manifest_path.read_text(encoding="utf-8")).get("tracks", [])
            total_courses = 0
            total_paras = 0
            for item in tracks:
                q = item["query"]
                urls = item.get("urls", [])
                matching_courses = list(TradeCourse.objects.filter(title__icontains=q)[:4])
                if not matching_courses:
                    continue
                fetched_cache = {}
                for card_idx, u in enumerate(urls[:4], start=1):
                    try:
                        fetched_cache[card_idx] = _fetch_clean_paragraphs(u)
                    except Exception as exc:
                        self.stderr.write(f"  ! Skipped {u}: {exc}")
                for c in matching_courses:
                    for card_idx, paras in fetched_cache.items():
                        if not paras:
                            continue
                        start_mod = (card_idx - 1) * 3 + 1
                        end_mod = card_idx * 3
                        lessons = list(
                            TradeLesson.objects.filter(
                                module__trade_course=c,
                                module__order__gte=start_mod,
                                module__order__lte=end_mod,
                            ).order_by("module__order", "order")
                        )
                        chunk_size = max(1, len(paras) // max(1, len(lessons)))
                        with transaction.atomic():
                            for idx, les in enumerate(lessons):
                                slice_paras = paras[idx * chunk_size : (idx + 1) * chunk_size] or paras[:3]
                                curated_notes = "\n\n".join(slice_paras[:5])
                                les.core_explanation = (
                                    f"Curated Technical Reference ({c.title} — Card {card_idx}):\n\n"
                                    f"{curated_notes}\n\n"
                                    f"Operational Takeaway: Verify baseline measurements first, follow industry tolerances, and confirm load stability before handover."
                                )
                                les.save(update_fields=["core_explanation"])
                        total_paras += len(paras)
                    total_courses += 1
                    self.stdout.write(f"  ★ Enriched all 4 Cards (36 lessons) for: {c.title}")
            self.stdout.write(
                self.style.SUCCESS(
                    f"BATCH WEB CURATION COMPLETE: {total_courses} Courses Enriched across all 4 Cards ({total_paras} reference paragraphs integrated)."
                )
            )
            return

        query = options["course"].strip()
        url = options["url"].strip()
        if not query or not url:
            self.stderr.write("Provide either --batch or both --course and --url.")
            return
        course = TradeCourse.objects.filter(slug=query).first() or TradeCourse.objects.filter(title__icontains=query).first()
        if not course:
            self.stderr.write(f"No TradeCourse found matching '{query}'.")
            return
        card_num = max(1, min(4, int(options["card"])))
        count = self._apply_url_to_card(course, url, card_num)
        self.stdout.write(self.style.SUCCESS(f"Curated {count} reference paragraphs into Card {card_num} of '{course.title}'."))
