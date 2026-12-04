import gc
import json
from django.core.management.base import BaseCommand
from vocational.models import TradeCourse, TradeLesson

IT_KEYWORDS = (
    "wordpress", "javascript", "html", "css", "linux", "windows", "macos",
    "excel", "powerpoint", "outlook", "google workspace", "gimp", "inkscape",
    "blender", "scribus", "audacity", "kdenlive", "openshot", "comptia",
    "cisco", "ccna", "cissp", "aws", "azure", "google cloud", "gcp",
    "quantum", "blockchain", "cryptocurrency", "virtual and augmented",
    "game development", "mobile app", "e-commerce", "chrome os", "libreoffice",
)

DEFAULT_TABLE = {
    "caption": "Field Inspection, Tolerance & Quality Verification Matrix",
    "headers": ["Stage", "Verification Parameter", "Acceptance Standard", "Corrective Action"],
    "rows": [
        ["1. Intake & Safety", "Hazard Lockout & Baseline Log", "Zero live/unprotected hazards; pre-work readings recorded", "Halt work, isolate energy/data source, document baseline"],
        ["2. Subsystem Isolation", "Half-Split Boundary Check", "Fault isolated to single module, rail, or pipeline stage", "Test upstream input vs downstream output before replacing parts"],
        ["3. Precision Execution", "Manufacturer / Industry Spec", "All fasteners, connections, or configs within rated tolerance", "Re-torque, re-terminate, or re-validate before power-up"],
        ["4. Load & Handover QC", "Sustained Operating Load Test", "Stable operation under full load with zero fault alerts", "Log post-work metrics and complete client sign-off sheet"],
    ],
}


def pick_diagram(title: str, cat: str):
    blob = f"{title} {cat}".lower()
    if any(k in blob for k in ("solar", "inverter", "pv", "battery", "wind", "hydro", "renewable", "flywheel", "electrical")):
        return "vocational/diagrams/solar_pv_architecture.svg", "Off-Grid Solar PV, MPPT Charge Controller, DC Protection & Inverter Schematic"
    if any(k in blob for k in ("laptop", "smartphone", "pc", "hardware", "repair", "automotive", "engine", "motorcycle", "marine", "boat", "generator", "appliance")):
        return "vocational/diagrams/hardware_diagnostics_flow.svg", "ESD-Safe Hardware Teardown, Power-Rail Half-Split Isolation & QC Workflow"
    if any(k in blob for k in ("cctv", "intercom", "network", "cisco", "ccna", "security", "drone")):
        return "vocational/diagrams/cctv_poe_network.svg", "IP/PoE Surveillance, Structured Cat6 Cabling, VLAN & NVR Architecture"
    if any(k in blob for k in ("ai", "machine learning", "python", "django", "web", "wordpress", "cloud", "aws", "azure", "gcp", "linux", "windows", "software", "database", "sql", "javascript", "html")):
        return "vocational/diagrams/software_ai_architecture.svg", "Production Software, Cloud Security, Indexed Data & CI/CD Deployment Architecture"
    if any(k in blob for k in ("poultry", "fish", "catfish", "agri", "farm", "piggery", "cattle", "beekeeping", "hydroponic", "aquaponic", "crop", "garri")):
        return "vocational/diagrams/agri_enterprise_cycle.svg", "Commercial Agribusiness Biosecurity, Feed Conversion Ratio (FCR) & Value-Chain Cycle"
    return "vocational/diagrams/universal_field_standard.svg", "SkillsContinua 4-Stage Field Diagnostic, Precision Execution & Handover Standard"


class Command(BaseCommand):
    help = "Low-memory chunked enrichment of vocational courses & lessons with SVG diagrams and structured tables."

    def handle(self, *args, **options):
        print("Starting low-memory vocational enrichment...", flush=True)
        updated_courses = 0
        for c in TradeCourse.objects.only("id", "title", "required_tools", "safety_guidelines").iterator(chunk_size=100):
            t = c.title.lower()
            if any(k in t for k in IT_KEYWORDS) and "HACCP" in (c.required_tools or ""):
                c.required_tools = (
                    "Git & GitHub CLI, VS Code, Local Staging Server / CMS Environment, "
                    "Browser DevTools & Lighthouse Auditor, SSL/TLS & Automated Backup Suite"
                )
                c.safety_guidelines = (
                    "Never edit live production databases or core files without a verified full-site backup. "
                    "Enforce strong admin authentication, least-privilege roles, and SSL/HTTPS before launch."
                )
                c.save(update_fields=["required_tools", "safety_guidelines"])
                c.glossary_terms.filter(term__in=["Unit Economics", "COGS", "Working Capital"]).delete()
                updated_courses += 1

        print(f"Course check done ({updated_courses} IT/CMS courses updated). Streaming lessons in batches...", flush=True)

        qs = (
            TradeLesson.objects.select_related("module__trade_course__category")
            .only(
                "id",
                "visual_asset_path",
                "visual_caption",
                "reference_table",
                "module__trade_course__title",
                "module__trade_course__category__name",
            )
            .order_by("id")
        )

        batch = []
        scanned = 0
        updated_lessons = 0

        for l in qs.iterator(chunk_size=250):
            scanned += 1
            changed = False
            path, cap = pick_diagram(l.module.trade_course.title, l.module.trade_course.category.name)
            if not l.visual_asset_path or not l.visual_asset_path.startswith("vocational/diagrams/"):
                l.visual_asset_path = path
                l.visual_caption = cap
                changed = True

            rt = l.reference_table
            if isinstance(rt, str):
                try:
                    rt = json.loads(rt) if rt.strip() else {}
                except Exception:
                    rt = {}
            if not isinstance(rt, dict) or not rt.get("rows"):
                l.reference_table = DEFAULT_TABLE
                changed = True
            elif rt is not l.reference_table:
                l.reference_table = rt
                changed = True

            if changed:
                batch.append(l)

            if len(batch) >= 250:
                TradeLesson.objects.bulk_update(
                    batch,
                    ["visual_asset_path", "visual_caption", "reference_table"],
                    batch_size=250,
                )
                updated_lessons += len(batch)
                batch.clear()
                gc.collect()

            if scanned % 2500 == 0:
                print(f"  ...scanned {scanned} lessons ({updated_lessons} updated so far)", flush=True)

        if batch:
            TradeLesson.objects.bulk_update(
                batch,
                ["visual_asset_path", "visual_caption", "reference_table"],
                batch_size=250,
            )
            updated_lessons += len(batch)
            batch.clear()
            gc.collect()

        msg = f"Enrichment complete: scanned {scanned} lessons, updated {updated_lessons} lessons and {updated_courses} IT/CMS courses."
        print(msg, flush=True)
        self.stdout.write(self.style.SUCCESS(msg))
