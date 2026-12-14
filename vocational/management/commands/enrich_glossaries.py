from django.core.management.base import BaseCommand
from vocational.models import TradeCourse, TradeGlossaryTerm

UNIVERSAL_TERMS = [
    ("SOP", "Standard Operating Procedure", "Step-by-step written instructions ensuring safe, repeatable, and compliant execution of a technical or business task.", "Follow the bench or site SOP before powering on equipment or handling client assets.", "safety"),
    ("PPE", "Personal Protective Equipment", "Protective gear such as insulated gloves, safety goggles, ear protection, or respirators worn to prevent workplace injury.", "Inspect PPE for tears or wear before starting any practical workshop or field task.", "safety"),
    ("QA / QC", "Quality Assurance & Quality Control", "Systematic inspection and testing procedures verifying that finished work meets technical and safety specifications.", "Complete a final QA checklist and functional test before signing off a customer job.", "standards"),
    ("BOM", "Bill of Materials", "Complete itemized list of raw materials, components, consumables, and quantities required to execute a project or repair.", "Prepare an accurate BOM before quoting a client so material costs and margins stay protected.", "business"),
    ("RCA", "Root Cause Analysis", "Structured diagnostic method used to identify the underlying cause of a fault rather than merely treating surface symptoms.", "Verify power supply, connections, and environmental factors before replacing expensive assemblies.", "diagnostics"),
    ("PM", "Preventive Maintenance", "Scheduled routine inspection, cleaning, calibration, and part replacement designed to prevent unexpected equipment failure.", "Log every PM service interval to extend equipment lifespan and preserve OEM warranty coverage.", "maintenance"),
    ("LOTO", "Lockout / Tagout", "Safety procedure ensuring dangerous energy sources are properly isolated and locked before maintenance or servicing begins.", "Always isolate mains or battery power and verify zero voltage before opening an enclosure.", "safety"),
    ("KPI", "Key Performance Indicator", "Measurable metric used to evaluate operational efficiency, first-time fix rate, customer satisfaction, or enterprise profitability.", "Track weekly job completion time, rework rate, and net margin to grow your practice.", "business"),
    ("OEM", "Original Equipment Manufacturer", "The company that originally designed and manufactured a specific component, tool, or subsystem.", "Consult OEM service manuals and torque/voltage tolerances when calibrating or sourcing spares.", "standards"),
    ("SLA", "Service Level Agreement", "Formal commitment between a service provider and client defining response times, deliverables, and warranty terms.", "State turnaround times, warranty scope, and diagnostic fees clearly in writing before work starts.", "business"),
]

DOMAIN_BOOSTERS = {
    "solar": [
        ("MPPT", "Maximum Power Point Tracking", "Charge controller algorithm that continuously adjusts operating voltage and current to harvest maximum wattage from PV modules.", "Use MPPT controllers on high-voltage string arrays to recover up to 25-30% more energy than PWM.", "sizing"),
        ("DoD", "Depth of Discharge", "Percentage of total battery capacity that has been discharged relative to its rated ampere-hour or kilowatt-hour capacity.", "Limit lead-acid DoD to 50% and LiFePO4 DoD to 80% to maximize cycle life.", "sizing"),
        ("Voc / Isc", "Open-Circuit Voltage & Short-Circuit Current", "Maximum unloaded voltage and maximum shorted current produced by a solar panel under Standard Test Conditions.", "Never exceed the inverter or MPPT controller maximum Voc rating on cold mornings.", "safety"),
    ],
    "computer": [
        ("ESD", "Electrostatic Discharge", "Sudden flow of static electricity between charged objects that can silently damage sensitive microchips and RAM.", "Wear a grounded ESD wrist strap and work on an anti-static mat whenever handling open PCBs.", "safety"),
        ("POST", "Power-On Self-Test", "Built-in firmware diagnostic sequence executed immediately when a computer powers on to verify CPU, RAM, and GPU.", "Interpret motherboard beep codes or diagnostic LEDs when a system fails to reach display output.", "diagnostics"),
        ("SMART", "Self-Monitoring, Analysis and Reporting Technology", "Drive-level telemetry system inside HDDs and SSDs that predicts impending storage failure.", "Check SMART health attributes during intake triage and back up user data immediately if warnings appear.", "diagnostics"),
    ],
    "ai": [
        ("LLM", "Large Language Model", "Deep-learning neural network trained on vast text corpora to generate, summarize, translate, and reason over language.", "Ground LLM prompts with clear context, constraints, and verification steps for reliable business output.", "core"),
        ("RAG", "Retrieval-Augmented Generation", "Architecture that connects an AI model to verified external documents or databases before generating answers.", "Use RAG over private manuals and SOPs to eliminate hallucinations in technical support workflows.", "core"),
        ("Prompt Hygiene", "Structured Prompt & Data Privacy Practice", "Discipline of writing clear, reproducible instructions while stripping sensitive customer PII before querying cloud AI tools.", "Never paste client passwords, bank credentials, or private medical/legal records into public AI prompts.", "safety"),
    ],
    "agri": [
        ("FCR", "Feed Conversion Ratio", "Ratio measuring the mass of feed input required to produce one unit of livestock or fish weight gain.", "Monitor weekly FCR to detect water quality issues, disease stress, or feed wastage early.", "operations"),
        ("Biosecurity", "Farm Biosecurity Protocol", "Preventive hygiene, quarantine, and access-control measures protecting crops and livestock from infectious outbreaks.", "Enforce footbaths, visitor logs, and 14-day quarantine for newly introduced stock.", "safety"),
        ("Post-Harvest Loss", "Post-Harvest Handling & Storage Loss", "Quantity and quality degradation occurring between harvest, processing, packaging, and market delivery.", "Control moisture content, cold-chain temperature, and airtight packaging to preserve market value.", "business"),
    ],
    "auto": [
        ("OBD-II", "On-Board Diagnostics Generation II", "Standardized vehicle diagnostic port and protocol providing real-time sensor telemetry and Diagnostic Trouble Codes (DTCs).", "Read freeze-frame data and live fuel trims alongside DTCs before clearing codes or ordering parts.", "diagnostics"),
        ("DTC", "Diagnostic Trouble Code", "Alphanumeric fault code stored by a vehicle ECU when a sensor reading falls outside calibrated operating limits.", "Cross-check P0xxx powertrain codes with physical wiring and vacuum tests before replacing sensors.", "diagnostics"),
        ("Torque Spec", "Calibrated Fastener Tightening Torque", "Exact rotational force (in Nm or ft-lbs) specified by the manufacturer for critical engine and chassis bolts.", "Always use a calibrated torque wrench on cylinder heads, lug nuts, and suspension components.", "safety"),
    ],
    "business": [
        ("COGS", "Cost of Goods Sold", "Direct material, packaging, and production labor costs attributable to the products or services sold in a period.", "Subtract COGS from gross revenue to determine true gross profit before overhead expenses.", "finance"),
        ("Cash Runway", "Operating Cash Flow & Working Capital Buffer", "Number of months a business can cover fixed operating expenses using available liquid cash reserves.", "Separate business operating cash from personal spending and maintain a 3-month expense reserve.", "finance"),
        ("Unit Economics", "Contribution Margin per Unit Sold", "Direct revenue minus variable cost per single item, service call, or client engagement.", "Verify positive unit economics before scaling marketing spend or taking inventory credit.", "finance"),
    ],
}


def pick_domain_terms(title_lower):
    chosen = []
    if any(k in title_lower for k in ["solar", "inverter", "battery", "wind", "hydro", "flywheel", "electrical", "power"]):
        chosen.extend(DOMAIN_BOOSTERS["solar"])
    if any(k in title_lower for k in ["computer", "laptop", "windows", "linux", "macos", "hardware", "network", "cyber", "server", "cloud", "aws", "azure", "gcp", "python", "web", "database"]):
        chosen.extend(DOMAIN_BOOSTERS["computer"])
    if any(k in title_lower for k in ["ai", "chatgpt", "machine learning", "data", "quantum", "blockchain"]):
        chosen.extend(DOMAIN_BOOSTERS["ai"])
    if any(k in title_lower for k in ["farm", "fish", "catfish", "poultry", "piggery", "cattle", "dairy", "bee", "apiculture", "agri", "hydroponics", "aquaponics", "garri"]):
        chosen.extend(DOMAIN_BOOSTERS["agri"])
    if any(k in title_lower for k in ["auto", "vehicle", "engine", "motorcycle", "keke", "marine", "boat", "outboard", "heavy earth"]):
        chosen.extend(DOMAIN_BOOSTERS["auto"])
    if any(k in title_lower for k in ["business", "marketing", "e-commerce", "financial", "bookkeeping", "importation", "tax", "grant", "leadership", "pmp", "project"]):
        chosen.extend(DOMAIN_BOOSTERS["business"])
    return chosen


class Command(BaseCommand):
    help = "Ensure every TradeCourse has at least 10 domain-relevant and universal glossary terms."

    def handle(self, *args, **options):
        created_total = 0
        courses_enriched = 0
        courses = list(TradeCourse.objects.all())
        for course in courses:
            existing = {t.lower().strip() for t in course.glossary_terms.values_list("term", flat=True)}
            if len(existing) >= 10:
                continue
            candidates = pick_domain_terms(course.title.lower()) + UNIVERSAL_TERMS
            next_order = course.glossary_terms.count() + 1
            added_for_course = 0
            for term, expansion, definition, field_app, group in candidates:
                if term.lower() in existing:
                    continue
                TradeGlossaryTerm.objects.create(
                    course=course,
                    category=course.category,
                    topic_group=group,
                    term=term,
                    full_expansion=expansion,
                    definition=definition,
                    field_application=field_app,
                    available_from_tier_1=True,
                    order=next_order,
                )
                existing.add(term.lower())
                next_order += 1
                added_for_course += 1
                created_total += 1
                if len(existing) >= 10:
                    break
            if added_for_course:
                courses_enriched += 1

        min_terms = min((c.glossary_terms.count() for c in courses), default=0)
        self.stdout.write(self.style.SUCCESS(
            f"Enriched {courses_enriched} courses with {created_total} glossary terms. Min per course: {min_terms}"
        ))
