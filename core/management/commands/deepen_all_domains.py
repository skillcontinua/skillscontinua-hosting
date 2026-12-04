from django.core.management.base import BaseCommand
from django.db import transaction

from vocational.models import TradeCourse, TradeLesson, TradeGlossaryTerm
from assessments.models import Quiz, Question


DOMAIN_ENRICHMENT_PACKS = [
    {
        "match": ["farm", "agri", "poultry", "fish", "aquaculture", "crop", "livestock", "cattle", "goat", "pig", "bee", "soil", "greenhouse", "veterinary"],
        "tools": "Digital Soil/Water pH & TDS Meter, Feed Weighing Scale, Infrared Thermometer, Biosecurity PPE & Footbath Kit, Farm Record Ledger",
        "safety": "Enforce strict biosecurity quarantine for new stock, wear PPE when handling agro-chemicals/disinfectants, and observe mandatory drug withdrawal windows.",
        "diagram": "[Site & Soil/Water Audit] ---> [Biosecurity & Housing Prep] ---> [Input / Feed & Nutrient Schedule] ---> [Daily Health/Yield Telemetry] ---> [Harvest & Grading]",
        "ref_table": (
            "Enterprise / Parameter | Optimal Target Range | Warning Threshold | Immediate Corrective Action\n"
            "Catfish / Tilapia Water pH | 6.8 – 7.8 pH | < 6.2 or > 8.5 pH | Partial water exchange + agricultural lime buffer\n"
            "Dissolved Oxygen (DO) | >= 5.0 mg/L | < 3.5 mg/L | Activate aeration/paddlewheel & pause feeding\n"
            "Broiler Brooding Temp | 32–34°C (Wk 1) -> 24°C (Wk 4) | Huddling or panting | Adjust heat lamps & cross-ventilation curtains\n"
            "Crop Soil pH (Most Staples) | 6.0 – 6.8 pH | < 5.5 pH | Apply dolomitic lime 3 weeks pre-planting"
        ),
        "scenario": (
            "Agribusiness Turnaround Case: A 2,000-bird poultry unit suffers rising FCR (Feed Conversion Ratio) and damp litter in Week 3. "
            "Calibrating nipple drinker pressure, improving ridge ventilation, and eliminating feed trough spillage cuts feed waste by 14% within 10 days."
        ),
        "glossary": [
            ("FCR", "Feed Conversion Ratio", "Total kilograms of feed consumed divided by kilograms of live weight or egg mass produced."),
            ("Biosecurity", "Pathogen Exclusion Protocol", "Physical barriers, sanitation dips, and quarantine rules preventing infectious disease entry."),
            ("NPK Ratio", "Nitrogen-Phosphorus-Potassium Analysis", "Primary macronutrient percentages governing vegetative growth, root development, and fruiting."),
            ("Dissolved Oxygen", "Available Water Oxygen (mg/L)", "Critical aquatic respiration metric determining fish feeding efficiency and survival."),
        ],
        "questions": [
            ("What does a lower Feed Conversion Ratio (FCR) indicate in poultry or aquaculture production?",
             "Higher feed waste per kg of growth", "Higher efficiency—less feed required to produce 1 kg of meat/fish", "Lower water dissolved oxygen", "Delayed harvest maturity", "B",
             "FCR = Feed Fed / Weight Gain; a lower ratio means livestock convert feed into body mass more efficiently."),
            ("If pond Dissolved Oxygen drops below 3.5 mg/L at dawn, what is the FIRST corrective action?",
             "Double the morning pellet ration", "Halt feeding immediately and run mechanical aeration / fresh water inflow", "Add raw urea fertilizer", "Drain 80% of the pond at once", "B",
             "Digesting feed consumes extra oxygen; halting feeding while aerating prevents acute fish mortality."),
        ],
    },
    {
        "match": ["plumb", "weld", "carpentry", "wood", "masonry", "tiling", "paint", "pop ", "roof", "hvac", "refrigerat", "ac ", "building", "construction", "civil", "survey", "electrical"],
        "tools": "Laser Spirit Level, Digital Clamp Meter, HVAC Manifold Gauge Set, Inverter Welding Machine & Auto-Darkening Helmet, PPR Fusion Welder, Torque & PPE Kit",
        "safety": "Verify zero-energy lockout/tagout (LOTO) on electrical/pressurized lines, wear ANSI Z87.1 eye/face protection, and ensure active exhaust ventilation during welding/brazing.",
        "diagram": "[Blueprint & Load Calc] ---> [Material & Tolerance Check] ---> [Rough-In / Structural Fabrication] ---> [Pressure / Insulation / Load Test] ---> [Commissioning]",
        "ref_table": (
            "Trade System | Field Test / Standard | Pass Criteria | Failure Consequence\n"
            "PPR / Copper Plumbing | Hydrostatic Pressure Test | 1.5x working pressure for 60 min (0 drop) | Concealed wall leaks & structural damp\n"
            "Split AC (R410A / R32) | Vacuum Evacuation & Superheat | < 500 microns vacuum; zero decay | Moisture acidifies compressor oil\n"
            "Structural / Fillet Weld | Visual & Penetration Check | Uniform bead, zero undercut/porosity | Brittle joint fracture under dynamic load\n"
            "Electrical Sub-Circuit | Insulation & Earth Loop | >= 1.0 MΩ insulation; solid earth | Breaker nuisance trips or electrocution hazard"
        ),
        "scenario": (
            "Site Commissioning Case: A newly installed 2HP inverter split AC cools poorly after 20 minutes and freezes its suction line. "
            "Attaching manifold gauges and checking subcooling reveals trapped non-condensables from skipped vacuum evacuation—recovering refrigerant, pulling a 400-micron vacuum, and weighing in fresh charge restores full BTU output."
        ),
        "glossary": [
            ("LOTO", "Lockout / Tagout Energy Isolation", "Physical locking of electrical breakers or fluid valves before maintenance begins."),
            ("Superheat", "Refrigerant Vapor Temperature Above Boiling", "Diagnostic metric confirming all liquid refrigerant has evaporated before entering the compressor."),
            ("Hydrostatic Test", "Pressurized Water Pipe Integrity Check", "Pressurizing newly fused/jointed pipework above operating pressure prior to wall plastering."),
            ("Plumb & Square", "True Vertical and 90-Degree Alignment", "Foundational geometric reference verified via laser level and 3-4-5 triangle check."),
        ],
        "questions": [
            ("Why must an HVAC technician pull a deep vacuum (<500 microns) on copper line sets before releasing refrigerant?",
             "To warm up the outdoor condenser", "To remove air and moisture that cause acid formation and compressor failure", "To increase pipe diameter", "To test the thermostat batteries", "B",
             "Residual moisture reacts with refrigerant and POE oil to form corrosive acids and ice blockages."),
            ("When should a hydrostatic pressure test be performed on concealed PPR plumbing pipes?",
             "After tiling and painting are completed", "Before plastering or enclosing pipes inside walls/floors", "Only if a leak appears after 6 months", "With compressed air at 500 PSI", "B",
             "Testing before closing walls allows immediate joint correction without breaking finished masonry or tiles."),
        ],
    },
    {
        "match": ["barbing", "hair", "makeup", "nail", "beauty", "cosmetology", "fashion", "tailor", "sewing", "wig", "skincare", "spa"],
        "tools": "Cordless Zero-Gap Clippers & Trimmers, Barbicide Hospital-Grade Disinfectant Jar, Industrial Lockstitch & Overlock Machines, Tailoring Curves & Steamer, Color-Correct Studio Light",
        "safety": "Immerse metal blades, shears, and cuticle tools in EPA-registered disinfectant between every client. Perform 24-hour skin patch tests before chemical relaxers, dyes, or peels.",
        "diagram": "[Client Consultation & Patch/Measure] ---> [Sanitation & Prep] ---> [Precision Cut / Pattern / Formulation] ---> [Detailing & Finish] ---> [Aftercare & Rebooking]",
        "ref_table": (
            "Service Domain | Precision Parameter | Industry Standard | Client Safety / Quality Impact\n"
            "Clipper / Blade Sanitation | Disinfectant Contact Time | 10 min full immersion + blade spray | Eliminates fungal/bacterial cross-infection\n"
            "Garment Pattern Drafting | Ease & Seam Allowance | 1.5 cm standard seam; accurate grainline | Prevents puckering, pulling, and asymmetry\n"
            "Hair / Skin Chemical Prep | Strand & Patch Test | 24h behind-ear patch + elasticity check | Prevents chemical burns and breakage\n"
            "Studio Lighting | Color Rendering Index | CRI >= 95 (4000K–5000K neutral) | Prevents foundation/dye shade mismatch outdoors"
        ),
        "scenario": (
            "Studio Transformation Case: A bridal client requests a custom structured gown and flawless natural-light makeup for an outdoor ceremony. "
            "Drafting a calico toile mock-up first eliminates bodice gaping, while matching foundation under CRI-95 neutral lighting prevents flashback in photography."
        ),
        "glossary": [
            ("Barbicide Sanitation", "Hospital-Grade Non-Porous Disinfection", "Mandatory 10-minute immersion protocol destroying pathogens on metal grooming tools."),
            ("Grainline", "Fabric Warp/Weft Thread Alignment", "Pattern arrow aligned parallel to fabric selvage so garments hang without twisting."),
            ("CRI 95+", "High Color Rendering Index Lighting", "True-color illumination revealing accurate skin undertones and hair dye shades."),
            ("Toile / Muslin", "Test Garment Prototype", "Inexpensive cotton mock-up used to perfect bespoke fit before cutting expensive main fabric."),
        ],
        "questions": [
            ("What is the purpose of sewing a calico toile (muslin mock-up) before cutting expensive bespoke bridal or suit fabric?",
             "To practice threading the overlock machine", "To verify fit, balance, and seam lines so adjustments are made without risking costly fabric", "To shrink the lining fabric", "To replace body measurements", "B",
             "A toile reveals posture and fit adjustments safely before cutting delicate or expensive cloth."),
            ("Why is CRI 95+ lighting critical at a makeup or hair-coloring workstation?",
             "It heats up hair dye faster", "It reproduces true daylight colors so shades do not look mismatched outdoors", "It sanitizes makeup brushes", "It uses more electricity", "B",
             "Low-CRI bulbs distort red and yellow undertones, leading to inaccurate shade matching."),
        ],
    },
    {
        "match": ["business", "account", "finance", "marketing", "sales", "export", "import", "trade", "logistics", "project", "management", "leadership", "entrepreneur", "catering", "baking", "event", "writing", "communication", "hr", "law"],
        "tools": "Double-Entry Cashflow & Unit-Economics Ledger, CRM & Funnel Tracker, Written SLA/Contract Templates, HACCP Food/Operations Checklist, Cloud Backup Suite",
        "safety": "Maintain strict separation between business operating accounts and personal funds, execute signed written contracts before mobilization, and enforce HACCP hygiene/compliance.",
        "diagram": "[Market Validation & Unit Economics] ---> [SOP & Compliance Setup] ---> [Customer Acquisition Funnel] ---> [Fulfillment & QA] ---> [Cashflow Reconciliation & Scale]",
        "ref_table": (
            "Financial / Ops Metric | Formula | Healthy Benchmark | Risk Alert\n"
            "Gross Margin (%) | (Revenue - COGS) / Revenue x 100 | >= 40% services / >= 30% trade | Underpricing fails to cover overhead\n"
            "Operating Runway | Cash Balance / Monthly Net Burn | >= 6 months reserve | Cash crunch during seasonal dips\n"
            "Break-Even Volume | Fixed Costs / (Price - Variable Cost) | Tracked weekly per product line | Scaling unprofitable unit sales\n"
            "Receivables Discipline | Mobilization Deposit / Milestone | 60%–70% upfront on custom orders | Unpaid client credit starving working capital"
        ),
        "scenario": (
            "Enterprise Turnaround Case: A fast-growing catering and event enterprise generates strong monthly sales yet struggles to pay suppliers on time. "
            "Auditing recipe-level COGS reveals 18% unbilled ingredient waste and zero upfront mobilization deposits—instituting portion costing and 70% advance billing restores positive cashflow in 30 days."
        ),
        "glossary": [
            ("Unit Economics", "Revenue vs. Direct Cost per Single Sale", "Contribution margin generated by one customer order before fixed overhead."),
            ("COGS", "Cost of Goods Sold", "Direct raw materials, packaging, and direct labor consumed to deliver a product or service."),
            ("Working Capital", "Current Assets Minus Current Liabilities", "Liquid cash available to fund day-to-day inventory, payroll, and fulfillment."),
            ("SOP", "Standard Operating Procedure", "Documented step-by-step workflow enabling consistent quality as a team scales."),
        ],
        "questions": [
            ("If a business generates high revenue but consistently runs out of cash to restock inventory, which area requires immediate audit?",
             "Logo font selection", "Unit economics (COGS), receivables collection terms, and working-capital leakage", "Social media cover photo", "Office wall paint color", "B",
             "Revenue without positive contribution margin and upfront cash collection starves working capital."),
            ("What does Gross Margin measure?",
             "Total bank balance at year-end", "Percentage of revenue remaining after subtracting direct Cost of Goods Sold (COGS)", "Number of social media followers", "Total tax paid", "B",
             "Gross Margin = (Revenue - COGS) / Revenue, showing core production profitability before fixed overhead."),
        ],
    },
    {
        "match": ["python", "django", "web", "software", "programming", "data", "ai ", "artificial intelligence", "machine learning", "cloud", "linux", "database", "sql", "javascript", "react", "excel", "office", "digital", "ui", "ux", "graphic", "video"],
        "tools": "Git & GitHub CLI, VS Code, Python 3.11+ / Node LTS, PostgreSQL / SQLite, Docker / Linux Shell, Automated Pytest / Browser DevTools",
        "safety": "Never commit API keys, database passwords, or .env secrets to Git repositories. Validate and sanitize all user inputs against SQLi/XSS and test migrations on staging backups first.",
        "diagram": "[Client / UI Request] ---> [Auth & Input Validation] ---> [Service / Business Logic Layer] ---> [Indexed DB / Cache] ---> [Automated Tests & CI/CD Deploy]",
        "ref_table": (
            "Engineering Layer | Best Practice | Verification Tool | Production Failure Prevented\n"
            "Version Control | Atomic commits + .gitignore secrets | git status / pre-commit | Leaked credentials & broken rollbacks\n"
            "Database Queries | select_related / proper indexes | EXPLAIN ANALYZE / Django Debug | N+1 query latency spikes under traffic\n"
            "Input & Auth | Parameterized ORM + CSRF + RBAC | Pytest security suite | SQL injection & unauthorized data access\n"
            "Deployment | Migrations + healthcheck endpoint | CI pipeline + smoke test | Schema mismatch 500 errors on release"
        ),
        "scenario": (
            "Production Engineering Case: An API endpoint slows from 80ms to 4.2 seconds once user records pass 50,000 rows. "
            "Inspecting query logs reveals an N+1 loop fetching related records inside a serializer—adding select_related() and a composite database index drops latency back to 45ms."
        ),
        "glossary": [
            ("N+1 Query Problem", "Redundant Per-Row Database Queries", "Performance bottleneck where 1 query fetches N rows and triggers N extra queries in a loop."),
            ("Idempotency", "Repeatable Safe Execution", "Property ensuring running an operation or migration multiple times produces the exact same clean state."),
            ("RBAC", "Role-Based Access Control", "Permission architecture mapping user roles to explicit read/write/admin capabilities."),
            ("CI/CD", "Continuous Integration & Deployment", "Automated testing and release pipeline verifying every commit before production rollout."),
        ],
        "questions": [
            ("Which practice prevents API keys and database passwords from leaking into Git history?",
             "Renaming variables to secret_1", "Storing secrets in environment variables (.env) listed in .gitignore", "Commenting out passwords before committing", "Using base64 encoding in settings.py", "B",
             "Environment variables excluded via .gitignore keep credentials completely out of source control."),
            ("How do you eliminate an N+1 foreign-key query bottleneck in Django ORM?",
             "Add more print() statements", "Use select_related() / prefetch_related() to join related records in a single query", "Switch from PostgreSQL to CSV files", "Disable database indexes", "B",
             "select_related() performs an SQL JOIN so related objects are loaded in one query instead of N extra round-trips."),
        ],
    },
]


class Command(BaseCommand):
    help = "Upgrades all remaining domain courses (Agriculture, Construction/HVAC, Beauty/Fashion, Enterprise, Software/Digital) with authentic tables, scenarios, glossaries, and MCQ assessments."

    def handle(self, *args, **options):
        upgraded = 0
        new_quizzes = 0

        for course in TradeCourse.objects.select_related("category").all():
            # Skip courses already upgraded with domain-specific reference tables
            sample_les = TradeLesson.objects.filter(module__trade_course=course).first()
            if sample_les and "1. Pre-Work | Safety & PPE Check" not in (sample_les.reference_table or ""):
                continue

            hay = f"{course.title} {course.category.name}".lower()
            pack = None
            for item in DOMAIN_ENRICHMENT_PACKS:
                if any(kw in hay for kw in item["match"]):
                    pack = item
                    break
            if not pack:
                # Default to Enterprise/Professional Mastery pack for general professional courses
                pack = DOMAIN_ENRICHMENT_PACKS[3]

            with transaction.atomic():
                course.required_tools = pack["tools"]
                course.safety_guidelines = pack["safety"]
                course.save(update_fields=["required_tools", "safety_guidelines"])

                lessons = list(TradeLesson.objects.filter(module__trade_course=course).order_by("module__order", "order"))
                for idx, les in enumerate(lessons):
                    les.reference_table = pack["ref_table"]
                    les.diagram_or_visual_guide = pack["diagram"]
                    les.safety_and_traps = (
                        f"CRITICAL SAFETY & COMPLIANCE:\n{pack['safety']}\n\n"
                        f"Field Trap: Always verify baseline metrics in the Reference Table before committing materials or changes."
                    )
                    if idx % 3 == 2:
                        les.real_life_scenario = pack["scenario"]
                    les.save(update_fields=["reference_table", "diagram_or_visual_guide", "safety_and_traps", "real_life_scenario"])

                for g_idx, (term, expansion, definition) in enumerate(pack["glossary"], start=1):
                    qs = TradeGlossaryTerm.objects.filter(course=course, term=term).order_by("id")
                    defaults = {
                        "category": course.category,
                        "topic_group": "Domain Technical Standards",
                        "full_expansion": expansion,
                        "definition": definition,
                        "field_application": f"Applied during field execution and verification in {course.title}.",
                        "available_from_tier_1": True,
                        "order": g_idx,
                    }
                    if qs.exists():
                        first = qs.first()
                        qs.exclude(pk=first.pk).delete()
                        for k, v in defaults.items():
                            setattr(first, k, v)
                        first.save()
                    else:
                        TradeGlossaryTerm.objects.create(course=course, term=term, **defaults)

                quiz, q_created = Quiz.objects.get_or_create(
                    trade_course=course,
                    tier="tier_1",
                    title=f"{course.title[:160]} — Foundation Diagnostic Assessment",
                    defaults={
                        "instructions": "Answer all scenario questions carefully. A minimum score of 70% verifies readiness for applied practice.",
                        "quiz_type": "tier_exam",
                        "passing_score_percentage": 70,
                        "time_limit_minutes": 25,
                    },
                )
                if q_created:
                    new_quizzes += 1
                Question.objects.filter(quiz=quiz).delete()
                for q_order, (q_text, opt_a, opt_b, opt_c, opt_d, ans, expl) in enumerate(pack["questions"], start=1):
                    Question.objects.create(
                        quiz=quiz,
                        order=q_order,
                        is_scenario_question=True,
                        text=q_text,
                        option_a=opt_a,
                        option_b=opt_b,
                        option_c=opt_c,
                        option_d=opt_d,
                        correct_answer=ans,
                        explanation=expl,
                    )

            upgraded += 1
            if upgraded % 50 == 0:
                self.stdout.write(f"  ... upgraded {upgraded} domain courses ...")

        self.stdout.write(
            self.style.SUCCESS(
                f"ALL-DOMAIN DEEPENING COMPLETE: {upgraded} Courses Upgraded | {new_quizzes} New Quizzes Created | Total Active Quizzes: {Quiz.objects.count()}."
            )
        )
