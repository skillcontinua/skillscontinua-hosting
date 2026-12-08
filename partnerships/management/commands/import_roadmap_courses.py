# C:\hosting\skillscontinua_hosting\partnerships\management\commands\import_roadmap_courses.py
import csv
import re
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.core.management import call_command
from django.db import transaction
from django.utils.text import slugify

from partnerships.models import PartnerOrganization, RoadmapCourse
from vocational.models import TradeCourse


class Command(BaseCommand):
    help = "Bulk-import or update the 318-course roadmap from a UTF-8 CSV file."

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            type=str,
            default="partnerships/data/roadmap_catalog.csv",
            help="Relative or absolute path to the roadmap CSV file.",
        )

    @staticmethod
    def _to_bool(value, default=False):
        if value is None or str(value).strip() == "":
            return default
        return str(value).strip().lower() in ("1", "true", "yes", "y")

    @staticmethod
    def _to_int(value, default):
        if value is None or str(value).strip() == "":
            return default
        cleaned = re.sub(r"[^\d.]", "", str(value))
        return int(float(cleaned)) if cleaned else default

    @staticmethod
    def _to_list(value, default=None):
        if not value or not str(value).strip():
            return default or []
        return [item.strip() for item in str(value).split("|") if item.strip()]

    @transaction.atomic
    def handle(self, *args, **options):
        csv_path = Path(options["file"])
        if not csv_path.exists():
            raise CommandError(f"CSV file not found: {csv_path}")

        safety_board = PartnerOrganization.objects.filter(
            slug="occupational-safety-review-board"
        ).first()

        created_count = 0
        updated_count = 0

        with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row_num, row in enumerate(reader, start=2):
                if None in row:
                    raise CommandError(
                        f"CSV formatting error on row {row_num}: extra unquoted commas detected. "
                        "Enclose text fields containing commas in double quotes."
                    )

                title = (row.get("title") or "").strip()
                if not title:
                    continue

                slug = (row.get("slug") or slugify(title))[:255]
                pillar = (row.get("pillar") or "vocational").strip().lower()
                sub_category = (row.get("sub_category") or "General Technical").strip()
                status = (row.get("development_status") or "seeking_sponsor").strip().lower()
                tool_cost = (row.get("startup_tool_cost") or "low").strip().lower()

                budget_usd = self._to_int(row.get("sponsorship_budget_usd"), 1200)
                budget_ngn = self._to_int(row.get("sponsorship_budget_ngn"), budget_usd * 1500)
                duration_hours = self._to_int(row.get("duration_hours"), 20)

                linked_tc = TradeCourse.objects.filter(
                    title__icontains=title.split(",")[0].split("&")[0].strip()
                ).first()

                defaults = {
                    "pillar": pillar,
                    "sub_category": sub_category,
                    "title": title,
                    "summary": (row.get("summary") or "").strip(),
                    "trade_outcome": (
                        row.get("trade_outcome") or f"Certified {title} Technician"
                    ).strip(),
                    "search_synonyms": (row.get("search_synonyms") or "").strip(),
                    "duration_hours": duration_hours,
                    "is_free_tier": self._to_bool(row.get("is_free_tier"), default=True),
                    "is_low_data_friendly": self._to_bool(
                        row.get("is_low_data_friendly"), default=True
                    ),
                    "startup_tool_cost": tool_cost,
                    "startup_capital_estimate": (
                        row.get("startup_capital_estimate") or "Under $35 (₦50,000)"
                    ).strip(),
                    "languages_available": self._to_list(
                        row.get("languages_available"),
                        default=["en", "fr", "es", "pt", "sw", "ar", "ig"],
                    ),
                    "native_reviewed_languages": self._to_list(
                        row.get("native_reviewed_languages"), default=["en"]
                    ),
                    "collection_tags": self._to_list(row.get("collection_tags"), default=[]),
                    "development_status": status,
                    "sponsorship_budget_usd": budget_usd,
                    "sponsorship_budget_ngn": budget_ngn,
                    "oem_manual_reference": (row.get("oem_manual_reference") or "").strip(),
                    "requires_regulator_signoff": self._to_bool(
                        row.get("requires_regulator_signoff"), default=False
                    ),
                    "safety_endorsed_by": safety_board,
                    "linked_trade_course": linked_tc,
                    "sponsorship_deliverables": (
                        "1. Global co-branded curriculum & QR Competency Transcript badge\n"
                        "2. Official OEM manual & tool specifications embedded across 7+ languages\n"
                        "3. Multi-regional learner cohort completion, certification & employment telemetry report"
                    ),
                }

                _, created = RoadmapCourse.objects.update_or_create(
                    slug=slug,
                    defaults=defaults,
                )
                if created:
                    created_count += 1
                else:
                    updated_count += 1                    
        
        call_command("build_stakeholder_blueprints")
        
        self.stdout.write(
            self.style.SUCCESS(
                f"Roadmap import complete: {created_count} created, {updated_count} updated "
                f"(Total cataloged: {RoadmapCourse.objects.count()})."
            )
        )