import json
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from vocational.models import TradeCategory, TradeCourse, TradeModule, TradeLesson, TradeGlossaryTerm
from commerce.models import PriceTier


DOMAIN_PROFILES = [
    (["cyber", "security", "network", "hack", "cloud", "linux", "server", "firewall", "it ", "data", "ai ", "python", "web", "software", "programming", "computer", "digital"],
     "it-digital", "IT, Cybersecurity & Digital Systems",
     "Workstation/Linux CLI, Wireshark/Nmap, Backup & Encryption Suite, Surge-Protected Power",
     "Obtain written authorization before testing any network/system, isolate unknown binaries in sandboxes, and enforce MFA + 3-2-1 backups."),
    (["drone", "uav", "cctv", "intercom", "solar", "inverter", "phone", "smartphone", "laptop", "pc ", "electronic", "pcb", "micro-soldering", "arduino", "iot", "electrical", "wiring"],
     "electronics-iot", "Electronics, Drones, Solar & Smart Hardware",
     "Digital Multimeter, Soldering/Hot-Air Station, ESD Wrist Strap, Insulated Screwdrivers, Clamp Meter",
     "Isolate mains/DC breakers and disconnect LiPo/device batteries before probing circuits; never power drones with propellers attached indoors."),
    (["auto", "car", "vehicle", "engine", "obd", "diagnostic", "mechanic", "brake", "diesel", "hybrid", "ev ", "motorcycle", "marine", "boat"],
     "automotive-mechatronics", "Automotive, Marine & Mechatronics Diagnostics",
     "OBD-II Bidirectional Scanner, Digital Multimeter, Torque Wrench Set, Hydraulic Jack & Rated Axle Stands, Compression Gauge",
     "Always lock rated axle stands on level ground before working beneath a vehicle; wear eye/hand protection around hot fluids and high-voltage EV/hybrid buses."),
    (["barbing", "hair", "makeup", "nail", "beauty", "cosmetology", "fashion", "tailor", "sewing", "wig", "skincare", "spa"],
     "beauty-grooming-cosmetology", "Beauty, Grooming, Fashion & Personal Care",
     "Cordless Clippers/Trimmers, Hospital-Grade Disinfectant Jar, Styling/Makeup/Nail Kit, Ergonomic Chair & Lighting",
     "Sterilize blades, combs, and nippers between every client; perform patch tests before chemical or cosmetic applications."),
    (["farm", "agri", "poultry", "fish", "aquaculture", "crop", "livestock", "cattle", "goat", "pig", "bee", "soil", "greenhouse", "veterinary"],
     "agriculture-agribusiness", "Agriculture, Livestock & Agribusiness",
     "Soil/Water pH & TDS Meter, Biosecurity PPE, Feed Weighing Scale, Moisture Meter, Record-Keeping Ledger",
     "Enforce strict farm biosecurity footbaths, store agro-chemicals in locked ventilated cabinets, and observe withdrawal periods on livestock medications."),
    (["plumb", "weld", "carpentry", "wood", "masonry", "tiling", "paint", "pop ", "roof", "hvac", "refrigerat", "ac ", "building", "construction", "civil", "survey"],
     "construction-building-trades", "Construction, HVAC & Industrial Trades",
     "Laser Level, Pipe Wrench/Crimper, Manifold Gauge Set, Welding Helmet & Gloves, Tape Measure & PPE",
     "Wear ANSI eye/ear/respiratory PPE, verify structural load limits and live utility lines before cutting/drilling, and ventilate brazing/welding bays."),
    (["business", "account", "finance", "marketing", "sales", "export", "import", "trade", "logistics", "project", "management", "leadership", "entrepreneur", "catering", "baking", "event"],
     "enterprise-commerce-hospitality", "Enterprise, Finance, Hospitality & Trade",
     "Financial Ledger/Spreadsheet Template, POS & Inventory Tracker, Digital Marketing Toolkit, Food/Workspace Hygiene Kit",
     "Separate business and personal accounts from day one, verify regulatory/food-safety compliance, and document written client contracts."),
]

CARD_MODULES = [
    ("Card 1 (Foundation): Core Architecture, Tools & Safety", "tier_1", True, [
        ("System Architecture & Core Component Mastery", "Identify every primary subsystem, signal/value flow, and interface without guesswork."),
        ("Tools, Calibration & Pre-Work Safety Protocol", "Select and verify required instruments while eliminating safety and compliance hazards."),
        ("Baseline Inspection, Intake & Documentation", "Capture accurate baseline measurements before any intervention or adjustment."),
    ]),
    ("Card 2 (Applied Practice): Systematic Diagnostics & Execution", "tier_2", False, [
        ("Half-Split Fault Isolation & Root-Cause Analysis", "Eliminate guesswork by isolating subsystem boundaries systematically."),
        ("Reference Tolerances, Standards & Precision Execution", "Execute core procedures strictly within verified industry tolerances."),
        ("Quality Control, Reassembly & Verification", "Confirm full operational integrity before closing any task or work order."),
    ]),
    ("Card 3 (Systems Integration): Preventive Maintenance & Client Trust", "tier_3", False, [
        ("Load Testing, Stress Verification & Reliability", "Prove sustained stability under real operating loads before handover."),
        ("Preventive Maintenance & Failure-Mode Prevention", "Design proactive maintenance schedules that prevent costly client downtime."),
        ("Client Handover, Reporting & Transparent Quoting", "Build repeat referrals through clear diagnostic reporting and honest pricing."),
    ]),
    ("Card 4 (Mastery & Enterprise): Complex Cases & Leadership", "tier_3", False, [
        ("Multi-Fault & Intermittent Problem Resolution", "Isolate cascading or load-triggered failures in complex environments."),
        ("Workshop/Team Operations, Inventory & Costing", "Scale a high-trust, profitable practice with zero rework."),
        ("Master Capstone: End-to-End Live Practical Defense", "Demonstrate complete field readiness from intake to verified handover."),
    ]),
]



def _clamp_model_fields(instances):
    if not instances:
        return instances
    import hashlib
    model = instances[0].__class__
    char_limits = {
        f.name: f.max_length
        for f in model._meta.get_fields()
        if getattr(f, "max_length", None) and not f.is_relation
    }
    for obj in instances:
        for fname, max_len in char_limits.items():
            val = getattr(obj, fname, None)
            if isinstance(val, str) and len(val) > max_len:
                if "slug" in fname:
                    h = hashlib.sha1(val.encode("utf-8")).hexdigest()[:6]
                    setattr(obj, fname, f"{val[:max_len - 7]}-{h}")
                else:
                    setattr(obj, fname, val[:max_len])
    return instances

def _classify_course(title: str, raw_cat: str):
    hay = f"{title} {raw_cat}".lower()
    for keywords, slug, name, tools, safety in DOMAIN_PROFILES:
        if any(k in hay for k in keywords):
            return slug, name, tools, safety
    return (
        "general-vocational-mastery",
        "General Vocational & Professional Mastery",
        "Diagnostic Reference Manual, Precision Tool Kit, Measurement Gauges, Standard PPE",
        "Verify workspace safety, follow standard operating procedures, and log baseline and post-task verification checks.",
    )


class Command(BaseCommand):
    help = "Imports all 318+ consolidated courses and expands every course to the 4-Card / 36-Lesson Articulation standard."

    def add_arguments(self, parser):
        parser.add_argument("--limit", type=int, default=0, help="Optional cap on number of courses to import (0 = all)")

    def handle(self, *args, **options):
        catalog_path = Path("core/data/master_318_catalog.json")
        if not catalog_path.exists():
            self.stderr.write("Missing core/data/master_318_catalog.json")
            return

        payload = json.loads(catalog_path.read_text(encoding="utf-8"))
        entries = payload.get("courses", [])
        if options["limit"] > 0:
            entries = entries[: options["limit"]]

        self.stdout.write(f"Loaded {len(entries)} catalog entries. Synchronizing categories & courses...")

        # Cache categories
        cats = {}
        for _, slug, name, _, _ in DOMAIN_PROFILES:
            cat_obj, _ = TradeCategory.objects.get_or_create(
                slug=slug,
                defaults={"name": name, "description": f"Comprehensive hands-on courses in {name}."},
            )
            cats[slug] = cat_obj
        default_cat, _ = TradeCategory.objects.get_or_create(
            slug="general-vocational-mastery",
            defaults={"name": "General Vocational & Professional Mastery", "description": "Practical self-employment and enterprise skill tracks."},
        )
        cats["general-vocational-mastery"] = default_cat

        existing_slugs = set(TradeCourse.objects.values_list("slug", flat=True))
        new_courses = []
        seed_map = {}

        for item in entries:
            slug = item["slug"]
            seed_map[slug] = item.get("seed_lessons", [])
            if slug in existing_slugs:
                continue
            cat_slug, _, tools, safety = _classify_course(item["title"], item.get("category", ""))
            new_courses.append(
                TradeCourse(
                    category=cats.get(cat_slug, default_cat),
                    title=item["title"][:200],
                    slug=slug,
                    description=item.get("description") or f"Practical mastery in {item['title']}.",
                    tier="tier_1",
                    is_free_tier=True,
                    level=(item.get("level") or "Foundation to Master")[:50],
                    duration_hours=max(int(item.get("duration_hours") or 48), 48),
                    credential_awarded=f"Certified Practitioner — {item['title']}"[:200],
                    required_tools=tools,
                    safety_guidelines=safety,
                    field_tips_summary="Log baseline measurements first, isolate one subsystem at a time, and stress-test before client handover.",
                    course_glossary_overview=f"Core operational terms, safety thresholds, and diagnostic standards for {item['title']}.",
                    is_featured=False,
                )
            )
            existing_slugs.add(slug)

        if new_courses:
            clamped = _clamp_model_fields(new_courses)
            seen = set(TradeCourse.objects.values_list("slug", flat=True))
            deduped = []
            for c in clamped:
                if c.slug not in seen:
                    seen.add(c.slug)
                    deduped.append(c)
            new_courses = deduped
            TradeCourse.objects.bulk_create(new_courses, batch_size=200)
            self.stdout.write(self.style.SUCCESS(f"Created {len(new_courses)} new TradeCourses."))

        all_courses = list(TradeCourse.objects.select_related("category").all().order_by("id"))
        self.stdout.write(f"Expanding all {len(all_courses)} courses to 4 Cards / 36 Deep Lessons...")

        enriched_courses = 0
        for course in all_courses:
            existing_lesson_cnt = TradeLesson.objects.filter(module__trade_course=course).count()
            if existing_lesson_cnt >= 36:
                continue

            with transaction.atomic():
                # Clear partial/scanty modules so we build a clean, uniform 12-module / 36-lesson structure
                # while preserving any seed lesson titles/content from the legacy DB in Module 1
                legacy_seeds = seed_map.get(course.slug, [])
                existing_db_lessons = list(
                    TradeLesson.objects.filter(module__trade_course=course).order_by("module__order", "order", "id")
                )
                preserved = []
                for dbl in existing_db_lessons:
                    preserved.append({"title": dbl.title, "content": dbl.core_explanation or dbl.why_it_matters or ""})
                for sl in legacy_seeds:
                    if sl.get("title") and all(p["title"] != sl["title"] for p in preserved):
                        preserved.append(sl)

                TradeModule.objects.filter(trade_course=course).delete()

                created_mods = []
                mod_idx = 0
                for card_idx, (card_title, tier_code, is_free_card, mod_list) in enumerate(CARD_MODULES, start=1):
                    for m_short, m_why in mod_list:
                        mod_idx += 1
                        created_mods.append(
                            TradeModule(
                                trade_course=course,
                                title=f"Card {card_idx} • Module {mod_idx}: {m_short}",
                                tier=tier_code,
                                summary=f"{m_why} Built to the Skillscontinua 4-Card Articulation Standard.",
                                order=mod_idx,
                            )
                        )
                TradeModule.objects.bulk_create(_clamp_model_fields(created_mods))
                saved_mods = list(TradeModule.objects.filter(trade_course=course).order_by("order"))

                lesson_objs = []
                p_cursor = 0
                for m_idx, mod in enumerate(saved_mods, start=1):
                    is_free_card = (m_idx <= 3)
                    m_topic = mod.title.split(": ", 1)[-1]
                    angles = [
                        (f"{m_topic} — Core Principles & Setup", "Master foundational architecture, terminology, and safety setup."),
                        (f"{m_topic} — Step-by-Step Field & Diagnostic Protocol", "Execute calm, repeatable step-by-step procedures within specification."),
                        (f"{m_topic} — Real-World Fault Case & Verification Drill", "Resolve live client scenarios and verify stability under load."),
                    ]
                    for l_idx, (angle_title, angle_why) in enumerate(angles, start=1):
                        if p_cursor < len(preserved):
                            custom_title = preserved[p_cursor]["title"].strip()
                            custom_body = (preserved[p_cursor].get("content") or "").strip()
                            p_cursor += 1
                            final_title = custom_title if custom_title.startswith("Lesson") else f"Lesson {m_idx}.{l_idx}: {custom_title}"
                        else:
                            custom_body = ""
                            final_title = f"Lesson {m_idx}.{l_idx}: {angle_title}"

                        body_intro = f"{custom_body}\n\n" if custom_body else ""
                        lesson_objs.append(
                            TradeLesson(
                                module=mod,
                                title=final_title[:250],
                                slug=slugify(f"{course.slug}-m{m_idx}-l{l_idx}-{final_title}")[:240],
                                order=l_idx,
                                estimated_minutes=35,
                                is_free_preview=(is_free_card or l_idx == 1),
                                learning_objectives=(
                                    f"1. Master core concepts and operational parameters in {final_title}.\n"
                                    f"2. Execute the 4-stage field workflow for {course.title} safely and accurately.\n"
                                    f"3. Diagnose faults and prove full system reliability before handover."
                                ),
                                why_it_matters=(
                                    f"{angle_why} In {course.title}, disciplined execution prevents costly errors, "
                                    f"builds unshakeable client confidence, and increases earning capacity."
                                ),
                                core_explanation=(
                                    f"{body_intro}Operational Decision Framework ({course.title}):\n"
                                    f"1. Baseline First: Record initial measurements, logs, or physical state before touching adjustments.\n"
                                    f"2. Half-Split Isolation: Narrow faults to a single subsystem boundary before replacing components.\n"
                                    f"3. Precision Execution: Apply calibrated tools and manufacturer specifications.\n"
                                    f"4. Load Verification: Stress-test under real operating conditions before sign-off."
                                ),
                                step_by_step_field_guide=(
                                    f"Step 1 — Safety & Tool Prep (5 min): Verify power/hazard isolation and inspect required tools ({course.required_tools[:90]}).\n"
                                    f"Step 2 — Intake & Baseline Log (10 min): Record client symptoms and initial test readings.\n"
                                    f"Step 3 — Guided Execution (12 min): Perform the core procedure cleanly while checking intermediate test points.\n"
                                    f"Step 4 — Load Test & Handover (8 min): Verify stability under full load and document results."
                                ),
                                reference_table=(
                                    "Stage | Verification Parameter | Pass Standard | Corrective Action\n"
                                    "1. Pre-Work | Safety & PPE Check | 100% hazard isolation | Halt and secure environment\n"
                                    "2. Baseline | Input / Reference Metric | Within spec tolerance | Trace upstream supply\n"
                                    "3. Handover | Sustained Load Test | Zero faults / stable output | Re-verify connections & calibration"
                                ),
                                safety_and_traps=(
                                    f"Safety Mandate: {course.safety_guidelines[:180]}\n"
                                    f"Avoid Guessing: Never swap parts without confirming root cause via measurement."
                                ),
                                diagram_or_visual_guide="[Input / Supply] ---> [Protection & Control] ---> [Core Processing / Action] ---> [Output / Load] ---> [Verification Check]",
                                real_life_scenario=(
                                    f"Field Scenario ({course.title}): A client requires urgent resolution on a fault tied to {final_title}. "
                                    f"By logging baseline metrics first, isolating the root cause cleanly, and proving load stability at handover, "
                                    f"you resolve the issue on the first visit."
                                ),
                                practice_activity=(
                                    f"25-Minute Practical Drill:\n"
                                    f"1. Map the 4-stage workflow for {final_title} from memory.\n"
                                    f"2. Execute the step-by-step check on a bench setup or case log.\n"
                                    f"3. Draft a 5-line client handover verification note."
                                ),
                                checkpoint_questions=(
                                    f"1. Why must baseline measurements be logged before making adjustments in {final_title}?\n"
                                    f"2. How does half-split isolation reduce diagnostic time and cost?\n"
                                    f"3. What objective proof confirms readiness for client handover?"
                                ),
                            )
                        )
                TradeLesson.objects.bulk_create(_clamp_model_fields(lesson_objs), batch_size=100)

                # Ensure 12 glossary terms per course
                if TradeGlossaryTerm.objects.filter(course=course).count() < 12:
                    TradeGlossaryTerm.objects.filter(course=course).delete()
                    terms = [
                        TradeGlossaryTerm(
                            course=course,
                            category=course.category,
                            topic_group=f"Card {(i - 1) // 3 + 1} Standards",
                            term=f"{course.title[:26]} Key Concept #{i}",
                            full_expansion=f"Operational Standard & Diagnostic Reference #{i} — {course.title}",
                            definition=f"Core principle, measurement threshold, or safety protocol #{i} essential for mastery in {course.title}.",
                            field_application=f"Verified during baseline inspection and load testing in {course.title}.",
                            available_from_tier_1=(i <= 6),
                            order=i,
                        )
                        for i in range(1, 13)
                    ]
                    TradeGlossaryTerm.objects.bulk_create(_clamp_model_fields(terms))

                # Ensure PriceTier rows exist (Tier 2 & Tier 3 unlock cards; Tier 1 is always Free)
                if not PriceTier.objects.filter(trade_course=course).exists():
                    PriceTier.objects.bulk_create(_clamp_model_fields([
                        PriceTier(trade_course=course, tier="tier_2", price_amount=15000, currency="NGN", is_active=True, notes="Card 2 Applied Practice + Pro Certificate"),
                        PriceTier(trade_course=course, tier="tier_3", price_amount=25000, currency="NGN", is_active=True, notes="Cards 3 & 4 Full Mastery + Verifiable Transcript & Certificate"),
                    ]))

            enriched_courses += 1
            if enriched_courses % 25 == 0:
                self.stdout.write(f"  ... enriched {enriched_courses} courses so far ...")

        total_courses = TradeCourse.objects.count()
        total_lessons = TradeLesson.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f"318-STANDARD EXPANSION COMPLETE: {total_courses} Courses | {total_lessons} Deep Lessons (36+ Lessons/Course) | All PriceTiers & Glossaries Ready."
            )
        )
