# File path:
# C:\hosting\skillscontinua_hosting\vocational\management\commands\seed_offgrid_solar.py
from django.core.management.base import BaseCommand
from vocational.models import (
    TradeCategory,
    TradeCourse,
    TradeModule,
    TradeLesson,
    TradeGlossaryTerm,
)
from assessments.models import Quiz, Question


class Command(BaseCommand):
    help = (
        "Seeds the complete 3-tier Off-Grid Solar & Inverter Systems course, "
        "diagrams, reference tables, glossary, and assessments."
    )

    def handle(self, *args, **options):
        target_name = "Solar & Renewable Energy"
        target_description = (
            "Practical off-grid solar PV, battery storage, AC/DC protection, commissioning, "
            "and trade business operations designed for real-world field mastery."
        )

        category, _ = TradeCategory.objects.update_or_create(
            slug="solar-renewable-energy",
            defaults={
                "name": target_name,
                "description": target_description,
            },
        )
        if hasattr(category, "name_en"):
            category.name_en = target_name
        if hasattr(category, "description_en"):
            category.description_en = target_description
        if hasattr(category, "name_en") or hasattr(category, "description_en"):
            category.save()

        # =====================================================================
        # TIER 1 (FREE): FOUNDATION & SITE / LOAD AUDIT
        # =====================================================================
        tier1_course, _ = TradeCourse.objects.update_or_create(
            slug="off-grid-solar-tier-1-foundation",
            defaults={
                "category": category,
                "title": "Off-Grid Solar & Inverter Systems — Tier 1: Foundation & Site Audit",
                "description": (
                    "FREE TIER: Build real confidence with electrical safety habits, essential field tools, "
                    "roof & shading audits, daily Watt-Hour (Wh) load math, and core solar terminology."
                ),
                "tier": "tier_1",
                "is_free_tier": True,
                "level": "Foundation",
                "duration_hours": 6,
                "credential_awarded": "Tier 1 Foundation Readiness Record",
                "required_tools": (
                    "Digital Clamp Multimeter (DC/AC Volts & Amps), Non-Contact Voltage Tester, "
                    "Measuring Tape & Laser/String Line, Compass / Sun-Path & Shading App, "
                    "Insulated Screwdriver Set, Site Audit & Load Worksheet, Safety Boots, Goggles & Gloves"
                ),
                "safety_guidelines": (
                    "1. Always isolate power and lock/tag out breakers before touching conductors or opening enclosures.\n"
                    "2. Treat solar panels as live DC voltage sources whenever exposed to daylight or work lights.\n"
                    "3. Remove metal rings, chains, and watches; inspect ladders and roofs before climbing."
                ),
                "field_tips_summary": (
                    "Never rely on guesswork for inverter or battery size—audit every appliance's "
                    "running watts, motor surge behavior, and daily hours, and map shading from 9:00 AM to 4:00 PM."
                ),
                "course_glossary_overview": (
                    "Includes core electrical units (V, A, W, Wh, kWh, Ah), PV/MPPT terms "
                    "(Wp, Voc, MPPT, Series vs. Parallel), battery terms (DoD, SoC, BMS, LiFePO4), "
                    "and protection/mounting terms (MC4, MCB, SPD, EPDM, GND)."
                ),
                "is_featured": True,
            },
        )

        mod1, _ = TradeModule.objects.update_or_create(
            trade_course=tier1_course,
            order=1,
            defaults={
                "title": "Module 1: Safety Culture, Site Assessment & Energy Load Auditing",
                "tier": "tier_1",
                "summary": "Site inspection, shading analysis, appliance load math, and starter field glossary.",
            },
        )

        TradeLesson.objects.update_or_create(
            module=mod1,
            order=1,
            defaults={
                "title": "Step 1: Site Audit, Shading Analysis & Hazard Assessment",
                "estimated_minutes": 45,
                "is_free_preview": True,
                "learning_objectives": (
                    "- Inspect roofs, shading obstacles, cable paths, and equipment rooms before quoting.\n"
                    "- Identify structural, thermal, moisture, and electrical site hazards during a survey.\n"
                    "- Map shading windows between 9:00 AM and 4:00 PM and plan safe cable/equipment routing."
                ),
                "why_it_matters": (
                    "Missing afternoon shade or placing batteries in a hot, unventilated room ruins "
                    "system performance, triggers inverter faults, and shortens battery life from day one. "
                    "Accurate site audits protect both client satisfaction and technician profit margins."
                ),
                "core_explanation": (
                    "A reliable off-grid solar installation starts before any equipment is bought.\n"
                    "Even partial shading on a single panel in a series string can pull down the current "
                    "of the entire string and create localized hot spots.\n\n"
                    "SITE AUDIT REFERENCE MATRIX:\n"
                    "Check Area       | Key Standard / Inspection Point\n"
                    "-----------------+-------------------------------------------------------------\n"
                    "Sun & Shading    | Check 9AM, 12PM & 3-4PM for trees, tanks, walls & neighbors\n"
                    "Roof / Structure | Verify rafters/purlins, sheet condition, access & leaks\n"
                    "Equipment Room   | Cool, dry, shaded, ventilated; away from heat/fumes\n"
                    "Cable & Earthing | Short/clean PV & battery runs + accessible earth point"
                ),
                "step_by_step_field_guide": (
                    "PRE-WORK CHECK:\n"
                    "- Put on safety boots, protective eyewear, and high-visibility gear; inspect ladder rungs and feet on firm, level ground.\n\n"
                    "FIELD AUDIT STEPS:\n"
                    "1. Measure usable roof or ground footprint, tilt/orientation options, and structural support members.\n"
                    "2. Record shading objects and check how shadows move across the proposed array area between 9:00 AM and 4:00 PM.\n"
                    "3. Inspect the proposed inverter/battery location for airflow clearance, dry walls/floor, and distance from heat sources.\n"
                    "4. Measure approximate cable lengths from array to charge controller/inverter and from battery bank to inverter.\n"
                    "5. Note existing distribution board (DB) layout, heavy heating/motor circuits, and earthing conditions.\n\n"
                    "POST-AUDIT CHECK:\n"
                    "- Sketch a simple site layout showing array zone, cable route, equipment wall, and shaded/unshaded hours before preparing a quote."
                ),
                "reference_table": {
                    "caption": "4B. Site Audit & Shading Inspection Matrix",
                    "headers": ["Check Area", "Target Standard", "Field Verification Step"],
                    "rows": [
                        ["Sun & Shading", "Unshaded 09:00-16:00 array window", "Check shadows at morning, midday, and late afternoon"],
                        ["Roof / Structure", "Sound rafters/purlins & weather seal", "Inspect mounting span, sheet integrity, and leak paths"],
                        ["Equipment Room", "Cool, dry, ventilated, shaded bay", "Confirm clearance and distance from heat/moisture"],
                        ["Cable & Earthing", "Short DC runs + solid ground bond", "Measure cable routes and locate earth electrode point"],
                    ],
                },
                "safety_and_traps": (
                    "- TRAP (Fragile Roof Sheets & Glass): Never step on brittle roofing sheets, skylights, or solar module glass; bridge across structural supports or use proper staging.\n"
                    "- TRAP (Hot Inverter/Battery Closets): Mounting inverters and batteries inside sealed cupboards or direct afternoon sun causes thermal derating and early battery degradation.\n"
                    "- TRAP (Ignoring Future Obstacles): Young trees, unbuilt walls, or future water tanks near the array can create severe shade within months."
                ),
                "diagram_or_visual_guide": (
                    "[Roof / Array Zone] ===(DC PV Cables + SPD/MCB)===> [Cool, Shaded Equipment Room]\n"
                    "   - Check 9AM / 12PM / 3-4PM shadows               - Battery Bank <-> Inverter (short, thick leads)\n"
                    "   - Keep clear of chimneys/tanks/trees               - Essential AC Sub-DB <-> Heavy Loads separated"
                ),
                "visual_caption": "Site audit zones: unshaded solar array path, DC protection route, and cool equipment bay.",
                "real_life_scenario": (
                    "During a 10:30 AM site visit, a homeowner's roof looks completely clear. However, a tall "
                    "overhead water tank and neighbor's wall cast a shadow across the eastern edge of the roof by 2:00 PM. "
                    "By moving the array slightly west and keeping shaded zones clear, daytime battery charging stays strong through late afternoon."
                ),
                "practice_activity": (
                    "Perform a 20-minute site audit on a home, shop, or workshop: measure the available mounting area, "
                    "list every potential shading object and time of day it casts shade, pick an equipment location, "
                    "and estimate PV-to-inverter and battery-to-inverter cable distances."
                ),
                "checkpoint_questions": (
                    "1. Why can shading just one panel in a series string hurt the whole string's output?\n"
                    "2. What makes a room unsuitable for housing a battery bank and inverter?\n"
                    "3. Which three times of day should you pay special attention to when checking shade?"
                ),
                "structured_quiz": [
                    {
                        "question": "Why should you check shading across morning, midday, and late afternoon during a site audit?",
                        "options": [
                            "Moving shadows from nearby structures or trees can shade the array later in the day",
                            "Solar panels only generate power after 3:00 PM",
                            "Roof tilt changes automatically every two hours",
                            "Shade improves battery charging efficiency",
                        ],
                        "answer_index": 0,
                        "explanation": "Shadows shift across the day; afternoon shade can cut charging right when peak solar hours matter.",
                    },
                    {
                        "question": "Which location is best for placing an off-grid inverter and battery bank?",
                        "options": [
                            "A cool, dry, shaded, well-ventilated space with clearance around equipment",
                            "A sealed metal box in direct afternoon sun",
                            "Directly above a steam or exhaust vent",
                            "Exposed to open rain on an unsealed ledge",
                        ],
                        "answer_index": 0,
                        "explanation": "Excess heat and moisture accelerate component stress and shorten battery life.",
                    },
                ],
            },
        )

        TradeLesson.objects.update_or_create(
            module=mod1,
            order=2,
            defaults={
                "title": "Step 2: Appliance Load Audit, Surge Power & Daily Watt-Hour (Wh) Math",
                "estimated_minutes": 50,
                "is_free_preview": True,
                "learning_objectives": (
                    "- Calculate running power (W) and daily energy demand (Wh/day and kWh/day) accurately.\n"
                    "- Distinguish continuous running load from motor/compressor startup surge.\n"
                    "- Apply a 20% system loss factor and flag high-wattage resistive heating loads."
                ),
                "why_it_matters": (
                    "Clients judge solar systems by whether their appliances run without tripping and whether "
                    "power lasts through the night. Underestimating Wh/day or ignoring surge loads leads to "
                    "inverter shutoffs, dead batteries, and costly system upgrades."
                ),
                "core_explanation": (
                    "Power (Watts, W) tells you how fast energy is used at a moment: W = V x A (or read from the appliance rating plate).\n"
                    "Energy (Watt-hours, Wh) measures total energy consumed over time:\n\n"
                    "Daily Energy (Wh/day) = Running Power (W) x Hours Used per Day (h)\n"
                    "Adjusted Daily Demand = Raw Daily Wh x 1.20 (20% inverter/wiring/temperature loss allowance)\n"
                    "Daily Kilowatt-hours (kWh/day) = Adjusted Daily Wh / 1000\n\n"
                    "Always separate continuous running watts from startup surge on inductive loads "
                    "(refrigerators, freezers, pumps, compressors) and flag heavy resistive loads (kettles, irons, water heaters)."
                ),
                "step_by_step_field_guide": (
                    "PRE-WORK CHECK:\n"
                    "- Carry a load audit sheet, pen, and clamp meter; confirm appliance nameplates and circuit labels.\n\n"
                    "FIELD AUDIT STEPS:\n"
                    "1. List every appliance that will run on backup/solar power along with its rated Watts (or Volts x Amps).\n"
                    "2. Estimate realistic daily runtime hours (daytime hours vs. night/backup hours).\n"
                    "3. Compute Wh/day for each item (Watts x Hours) and sum to get raw daily Wh/day.\n"
                    "4. Multiply raw daily Wh/day by 1.20 to account for ~20% inverter, battery, and cable losses.\n"
                    "5. Flag motor/compressor/pump appliances requiring startup surge and isolate heavy resistive heaters from essential backup circuits.\n\n"
                    "POST-AUDIT CHECK:\n"
                    "- Review the adjusted Wh/day, peak simultaneous load, and surge requirements with the client before recommending system capacity."
                ),
                "reference_table": {
                    "caption": "4B. Load Audit Formula, Loss Factor & Surge Reference",
                    "headers": ["Load Parameter", "Formula / Rule", "Field Check"],
                    "rows": [
                        ["Daily Energy (Wh)", "Running Watts x Daily Hours", "Sum all active loads across 24 hours"],
                        ["System Loss Factor", "Raw Daily Wh x 1.20 (+20%)", "Covers inverter, battery, and wiring losses"],
                        ["Motor / Compressor Surge", "Higher than steady running W", "Identify fridges, pumps, and compressors early"],
                    ],
                },
                "safety_and_traps": (
                    "- TRAP (Confusing W with Wh): A 100W lamp running 6 hours uses 600Wh, not 100Wh.\n"
                    "- TRAP (Omitting the 20% Loss Allowance): Sizing batteries/PV to raw nameplate Wh leaves zero margin for inverter conversion losses.\n"
                    "- TRAP (High-Wattage Resistive Loads): Kettles, irons, ovens, and water heaters consume large Wh quickly and drain batteries fast."
                ),
                "diagram_or_visual_guide": (
                    "[Appliance Nameplate (W or V*A)] + [Daily Hours (h)]\n"
                    "        |\n"
                    "        +---> Raw Wh/day = W * h ---> x 1.20 Loss Factor = Adjusted Daily Wh/day\n"
                    "        +---> Check Surge (Motors/Pumps/Fridges) ---> Separate Essential vs Heavy Loads"
                ),
                "visual_caption": "Converting appliance wattage and runtime hours into adjusted daily Watt-hour demand and surge checks.",
                "real_life_scenario": (
                    "A shop owner asks for a system to run six LED lights, a Wi-Fi router, a ceiling fan, "
                    "and a beverage cooler. Logging actual daily hours and adding the 20% loss factor shows the cooler "
                    "cycles on and off all evening with a startup surge, while a small electric kettle is excluded from essential backup."
                ),
                "practice_activity": (
                    "Audit at least six appliances in a home or shop: record each item's wattage or voltage/current, "
                    "estimate daily hours, calculate raw Wh/day, and apply the 1.20 (+20%) system loss factor."
                ),
                "checkpoint_questions": (
                    "1. What is the difference between power in Watts (W) and energy in Watt-hours (Wh)?\n"
                    "2. How many Watt-hours does a 60W load use over 5 hours before and after the 20% loss factor?\n"
                    "3. Why do refrigerators and pumps need special attention during load planning?"
                ),
                "structured_quiz": [
                    {
                        "question": "How many Watt-hours (Wh) does a 60W device use over 5 hours before applying the 20% loss factor?",
                        "options": [
                            "300 Wh",
                            "65 Wh",
                            "12 Wh",
                            "600 Wh",
                        ],
                        "answer_index": 0,
                        "explanation": "Raw Energy (Wh) = Power (60 W) x Time (5 h) = 300 Wh (360 Wh after +20% loss factor).",
                    },
                    {
                        "question": "Why do we multiply raw daily Watt-hours by 1.20 during solar load auditing?",
                        "options": [
                            "To account for ~20% inverter, battery, and cable conversion losses",
                            "Because solar panels only work 20% of the year",
                            "To double the AC output voltage from 230V to 460V",
                            "To bypass battery low-voltage protection",
                        ],
                        "answer_index": 0,
                        "explanation": "Adding a 20% system loss allowance prevents undersizing PV arrays and battery banks.",
                    },
                ],
            },
        )