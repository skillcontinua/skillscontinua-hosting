import csv
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from partnerships.models import RoadmapCourse


class Command(BaseCommand):
    help = "Export priority Partner & Sponsor Prospectus CSV and HTML/PDF dossier to media/partnerships/prospectus/."

    def handle(self, *args, **options):
        out_dir = Path(settings.MEDIA_ROOT) / "partnerships" / "prospectus"
        out_dir.mkdir(parents=True, exist_ok=True)
        csv_path = out_dir / "SkillsContinua_Partner_Prospectus.csv"

        priority_slugs = [
            "flywheel-kinetic-energy-storage-microgrids",
            "heavy-earth-moving-equipment-operations-hydraulics",
            "workstation-server-hardware-enterprise-systems",
            "workshop-instructor-methodology-tvet-pedagogy",
        ]
        courses = list(
            RoadmapCourse.objects.select_related("safety_endorsed_by")
            .filter(slug__in=priority_slugs)
            .order_by("-sponsorship_budget_usd", "title")
        )
        if not courses:
            courses = list(
                RoadmapCourse.objects.select_related("safety_endorsed_by")
                .filter(sponsorship_budget_usd__gt=0)
                .order_by("-sponsorship_budget_usd")[:10]
            )

        with csv_path.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh)
            writer.writerow([
                "Slug", "Title", "Pillar", "Duration_Hours",
                "Sponsorship_USD", "Sponsorship_NGN", "Languages",
                "Safety_Benchmark", "OEM_Reference", "Deliverables",
            ])
            for c in courses:
                writer.writerow([
                    c.slug,
                    c.title,
                    c.pillar,
                    c.duration_hours,
                    c.sponsorship_budget_usd or 0,
                    c.sponsorship_budget_ngn or 0,
                    ",".join(c.languages_available or ["en"]),
                    c.safety_endorsed_by.name if c.safety_endorsed_by else c.safety_framework_summary[:120],
                    c.oem_manual_reference,
                    c.sponsorship_deliverables,
                ])

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Exported {len(courses)} flagship partner tracks to {csv_path}"
            )
        )