# C:\hosting\skillscontinua_hosting\partnerships\management\commands\build_stakeholder_blueprints.py
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from partnerships.models import (
    CourseStakeholderBlueprint,
    PartnerOrganization,
    RoadmapCourse,
    SponsoredEquipmentSlot,
)
from vocational.models import TradeCourse


DOMAIN_PROFILES = {
    "energy": {
        "keywords": ("solar", "inverter", "hydro", "flywheel", "battery", "power", "energy", "electrical"),
        "operator_sop": "Pre-start DC/AC bus voltage verification, charge-controller/governor status check, load-bank ramp-up, and daily kWh/frequency logging.",
        "operator_limits": "Never exceed inverter surge rating, battery Depth-of-Discharge (DoD) floor, or turbine overspeed/over-voltage thresholds.",
        "maint_sched": "Weekly: Terminal torque & dust/debris clearing. Monthly: Battery cell balance & surge arrester check. Semi-Annual: Insulation resistance & bearing/cooling service.",
        "maint_diag": "Isolate PV/turbine input, measure open-circuit voltage (Voc) and short-circuit current (Isc), inspect BMS/AVR fault logs, and thermal-scan busbars.",
        "safety_ppe": "1000V VDE insulated gloves, arc-flash face shield, dielectric boots, non-conductive helmet, and dry-powder/CO2 fire extinguisher.",
        "safety_loto": "Open DC isolator first, open AC main breaker, apply personal padlock + LOTO tag, and verify zero volts with a CAT III/IV meter before touching conductors.",
        "oem_std": "IEC 62446-1 (PV), IEC 61116 (Small Hydro), UL 1741 / IEEE 1547 Grid-Support & OEM Commissioning Manuals.",
        "oem_warranty": "Preserves manufacturer warranty by enforcing proper wire gauge, DC SPD surge protection, and documented commissioning sheets.",
        "tool_spec": "True-RMS 600V AC/DC Clamp Meter, Insulation Resistance Tester (Megohmmeter), MC4 Torque Crimper, and Infrared Thermometer.",
        "tool_cal": "Verify meter zero-offset and battery health before each site test; annual calibration against reference voltage source.",
        "bom": "MC4 connectors, DC/AC surge protective devices (SPDs), DIN-rail breakers, battery lugs, fuses, and cooling fans.",
        "starter_kit": "Technician Field Kit: Clamp meter, MC4 crimper/stripper set, VDE screwdriver set, and LOTO lockout kit.",
        "hub_lab": "Dedicated solar/power simulation wall, 48V battery bank test bench, earthing pit, and 1:5 kit-to-trainee ratio.",
        "hub_rubric": "Candidate must size a load profile, wire a protected DC-to-AC circuit with zero polarity errors, and execute LOTO shutdown under 3 minutes.",
        "kpis": "99%+ system uptime, zero reverse-polarity or undersized-cable callbacks, and full commissioning audit compliance.",
        "default_tool": ("CAT III 1000V Insulation & Clamp Diagnostic Kit", "diagnostic", "medium", "$35 – $55 (₦52,000 – ₦82,000)"),
    },
    "automotive_plant": {
        "keywords": ("automotive", "obd", "plant", "tractor", "hydraulic", "generator", "motorcycle", "engine", "diesel", "welding", "plumbing"),
        "operator_sop": "Walk-around fluid level check (engine oil, coolant, hydraulic fluid), belt/tire/track tension check, 3-minute idle warm-up, and hour-meter logging.",
        "operator_limits": "Maintain coolant temperature below 98°C, hydraulic pressure within OEM relief valve spec, and rated kVA/RPM governor limits.",
        "maint_sched": "Every 50–100 hrs: Air filter & fuel water-separator drain. Every 250–500 hrs: Oil/filter change, valve lash check, and hydraulic hose inspection.",
        "maint_diag": "Read OBD-II / J1939 live telemetry and freeze-frame DTCs, perform compression/leak-down and fuel-rail pressure tests, and check AVR/alternator excitation.",
        "safety_ppe": "Oil-resistant nitrile gloves, steel-toe safety boots, ANSI Z87.1 impact goggles, ear defenders (85dB+), and flame-retardant workwear.",
        "safety_loto": "Engage parking brake/wheel chocks, bleed residual hydraulic line pressure, disconnect negative battery terminal, and tag ignition switch.",
        "oem_std": "SAE J1939 Heavy-Duty Diagnostics, ISO 4413 Hydraulic Fluid Power Safety, and OEM Workshop Service Manuals.",
        "oem_warranty": "Prevents premature engine/pump failure by enforcing OEM fluid viscosity grades, genuine filtration, and torque specifications.",
        "tool_spec": "Bi-Directional OBD-II/J1939 Scanner, Hydraulic Pressure Gauge Kit (0–600 bar), Calibrated Torque Wrench, and Compression Tester.",
        "tool_cal": "Reset torque wrenches to zero after use; verify pressure gauges against master manifold prior to relief-valve adjustment.",
        "bom": "Oil/fuel/air filters, injector seals, hydraulic O-rings, spark plugs, AVR voltage regulators, belts, and gaskets.",
        "starter_kit": "Mobile Mechanic Service Kit: 46-pc metric socket set, torque wrench, feeler gauge, multimeter, and digital tachometer.",
        "hub_lab": "Ventilated engine/hydraulic bay, 3-ton jack stands, spill-containment floor mats, and live fault-bugged engine trainer.",
        "hub_rubric": "Candidate must isolate an injected sensor/fuel/ignition fault, torque fasteners to spec, and verify clean exhaust/voltage output.",
        "kpis": "35% reduction in unplanned fleet/generator downtime and verified first-time fault resolution.",
        "default_tool": ("Digital Engine Tachometer, Compression & Multimeter Service Kit", "diagnostic", "low", "$25 – $40 (₦38,000 – ₦60,000)"),
    },
    "marine_aero": {
        "keywords": ("marine", "aeronautics", "drone", "uav", "boat", "propulsion", "aviation"),
        "operator_sop": "Pre-launch/pre-departure hull/airframe inspection, fuel/LiPo cell balance verification, compass/IMU calibration, and weather/waterway clearance check.",
        "operator_limits": "Respect maximum payload weight, wind/sea-state limits, battery C-rate discharge thresholds, and EGT/coolant redlines.",
        "maint_sched": "Post-mission: Freshwater flush (marine) / motor-bearing & prop inspection (UAV). Every 50 hrs: Impeller, sacrificial anode, ESC, and linkage overhaul.",
        "maint_diag": "Inspect telemetry flight/engine logs, test stator/ESC phase resistance, check fuel-water separation, and verify control-surface/rudder actuator travel.",
        "safety_ppe": "Personal Flotation Device (marine), LiPo fire-containment bag, prop-guard barriers, eye/ear protection, and VHF/emergency beacon.",
        "safety_loto": "Remove propellers/kill-cord lanyard and disconnect main traction/starter battery before any bench or hull maintenance.",
        "oem_std": "IMO Marine Propulsion Maintenance Guidelines & ICAO / Civil Aviation Unmanned Aircraft Systems (UAS) Safety Standards.",
        "oem_warranty": "Enforces corrosion-prevention schedules, balanced propulsion assemblies, and traceable maintenance logbooks.",
        "tool_spec": "Digital Prop/Rotor Balancer, LiPo Internal Resistance Checker, Marine Compression & Lower-Unit Pressure Tester, and Pitot/IMU Calibrator.",
        "tool_cal": "Calibrate IMU/accelerometer on a leveled bench and verify torque drivers prior to airframe/transom assembly.",
        "bom": "Water-pump impellers, zinc anodes, marine gear lube, LiPo packs, carbon propellers, brushless bearings, and waterproof connectors.",
        "starter_kit": "Field Flight/Marine Tech Kit: Digital multimeter, soldering kit, prop balancer, seal puller, and marine grease gun.",
        "hub_lab": "Test tank / netted flight-test cage, ESD avionics bench, and vibration-isolated propulsion stand.",
        "hub_rubric": "Candidate must complete a pre-operation safety briefing, diagnose a propulsion/telemetry fault, and log an airworthy/seaworthy sign-off.",
        "kpis": "Zero mission-abort failures due to maintenance oversight and 100% regulatory logbook compliance.",
        "default_tool": ("Propulsion Thrust, Vibration & Telemetry Diagnostic Kit", "diagnostic", "medium", "$45 – $75 (₦68,000 – ₦112,000)"),
    },
    "ict_security": {
        "keywords": ("cctv", "smartphone", "phone", "laptop", "desktop", "server", "network", "electronics", "micro-soldering", "computer", "cyber"),
        "operator_sop": "ESD wrist-strap grounding check, NVR/server RAID & storage health check, thermal airflow verification, and configuration backup.",
        "operator_limits": "Observe PoE port wattage budgets, hot-air rework temperature/airflow limits (under 380°C near plastic connectors), and ESD thresholds.",
        "maint_sched": "Monthly: Camera lens/housing weather-seal check, dust filter cleaning, and firmware patching. Quarterly: UPS battery load test and thermal paste renewal.",
        "maint_diag": "Measure current draw on bench DC power supply, trace short-to-ground rails with thermal/rosin method, and verify Cat6 PoE continuity/attenuation.",
        "safety_ppe": "Grounded ESD wrist strap & mat, fume extractor with activated carbon filter, heat-resistant Kapton tape, and safety glasses.",
        "safety_loto": "Disconnect AC mains, PoE injector power, and internal laptop/phone battery flex cable before probing or desoldering components.",
        "oem_std": "IPC-7711/7721 Rework Standard, ANSI/ESD S20.20, ONVIF Profile S/G, and CompTIA A+/Server+ Diagnostics.",
        "oem_warranty": "Prevents board delamination, ESD latent failures, and water ingress caused by unsealed outdoor RJ45 couplers.",
        "tool_spec": "Temperature-Controlled Hot-Air & Soldering Station, Bench DC Power Supply (30V/5A), RJ45 Pass-Through Crimper, and PoE/LAN Tester.",
        "tool_cal": "Verify soldering tip temperature with external tip thermometer and confirm DC supply over-current protection (OCP) cutoff.",
        "bom": "Cat6 pure-copper cable, RJ45 plugs, IP66 junction boxes, BGA flux, solder paste, thermal pads, charging ICs, and CMOS batteries.",
        "starter_kit": "Electronics & Network Bench Kit: Precision driver set, multimeter, RJ45 crimper, LAN tester, ESD mat, and flux/solder pack.",
        "hub_lab": "Grounded ESD workbenches, fume extraction ducts, PoE switch rack, and fault-injected motherboards.",
        "hub_rubric": "Candidate must terminate a certified Cat6 PoE link, isolate a shorted power rail, and restore clean boot/video stream.",
        "kpis": "Under 2% RMA/repeat-repair rate and 100% weatherproof outdoor network commissioning.",
        "default_tool": ("ESD Bench Mat, Precision Driver & LAN/PoE Verifier Kit", "tool", "low", "$20 – $32 (₦30,000 – ₦48,000)"),
    },
    "agro_beauty": {
        "keywords": ("poultry", "fishery", "aquaculture", "piggery", "apiculture", "barbering", "beauty", "salon", "agro", "crop", "livestock"),
        "operator_sop": "Daily hygiene/biosecurity sanitization, water/brooder/sterilizer parameter logging, input rationing, and client/flock health intake screening.",
        "operator_limits": "Maintain pond dissolved oxygen/pH, brooder temperature, or clipper/UV sterilizer contact time strictly within biological safety bounds.",
        "maint_sched": "Daily: Equipment disinfection, drinker/feeder/clipper blade oiling. Weekly: Water quality/hygiene audit and inventory reconciliation.",
        "maint_diag": "Trace Feed Conversion Ratio (FCR) or water-parameter drift early; inspect clipper motor brushes/alignment and UV lamp output.",
        "safety_ppe": "Nitrile/rubber gloves, waterproof boots/apron, respirator mask (for disinfectants/smokers), and first-aid antiseptic kit.",
        "safety_loto": "Unplug aerators, heaters, clippers, and sterilizers before blade disassembly, tank cleaning, or electrical servicing.",
        "oem_std": "FAO Biosecurity & Good Husbandry Guidelines and WHO Infection Prevention & Control Standards for Grooming Studios.",
        "oem_warranty": "Extends aerator, pump, incubator, and rotary clipper motor lifespan through scheduled cleaning and lubrication.",
        "tool_spec": "Digital Water pH/TDS/Temp Meter, Spring/Digital Weighing Scale, Zero-Gap Clipper Alignment Gauge, and UV/Barbicide Sterilizer.",
        "tool_cal": "Calibrate pH meters with buffer solution weekly and zero weighing scales before feed/harvest measurement.",
        "bom": "Sanitizing disinfectants, pH buffer sachets, clipper blades & lubricating oil, neck strips, smoker fuel, and biosecurity footbath mats.",
        "starter_kit": "Micro-Enterprise Starter Pack: Measurement/testing kit, sanitation supplies, maintenance oil/spares, and daily ledger templates.",
        "hub_lab": "Model demonstration pond/pen or hygiene-compliant salon workstation with live diagnostic instrumentation.",
        "hub_rubric": "Candidate must execute full biosecurity/sterilization protocol, record accurate parameter readings, and calculate unit break-even margin.",
        "kpis": "Lower livestock mortality / zero cross-contamination incidents and documented positive gross margin per cycle.",
        "default_tool": ("Digital Field Testing, Calibration & Hygiene Starter Kit", "starter_kit", "low", "$18 – $30 (₦27,000 – ₦45,000)"),
    },
    "pedagogy_heutagogy": {
        "keywords": ("instructor", "methodology", "fabrication", "reverse-engineering", "pedagogy", "heutagogy"),
        "operator_sop": "Session briefing, workshop safety walkthrough, competency rubric calibration, and post-session equipment sign-in.",
        "operator_limits": "Enforce strict maximum trainee-to-live-bench ratios and halt practical tests immediately upon any PPE or LOTO violation.",
        "maint_sched": "Weekly: Training rig fault-reset verification and consumable restocking. Monthly: Assessment rubric calibration across partner hubs.",
        "maint_diag": "Analyze cohort assessment pass/fail clusters to identify curriculum bottlenecks or defective lab instruments.",
        "safety_ppe": "Instructor high-visibility safety vest, eye/ear protection, and master LOTO supervisor key.",
        "safety_loto": "Supervisor LOTO audit before energizing any student-wired circuit or mechanical assembly.",
        "oem_std": "ISO 21001 Educational Organizations Management & Competency-Based TVET Assessment Standards.",
        "oem_warranty": "Protects donated OEM training kits through supervised bench checkout and structured student handling.",
        "tool_spec": "Master Reference Multimeter, Digital Calipers, Prototype Fabrication Hand Tools, and QR Assessment Verification Tablet.",
        "tool_cal": "Cross-check student meters against hub master reference instruments before every practical exam.",
        "bom": "Replacement fuses, test leads, prototyping stock, safety signage, and printed job-sheet rubrics.",
        "starter_kit": "Hub Assessor & R&D Kit: Digital calipers, reference multimeter, LOTO supervisor lockset, and grading checklists.",
        "hub_lab": "Accredited multi-trade assessment bay with lockable OEM demo-kit storage and QR credential issuance station.",
        "hub_rubric": "Assessor/R&D lead must validate 3 fault-isolation scenarios and submit auditable Tier 2 score logs.",
        "kpis": "95%+ inter-assessor grading consistency and auditable employment/enterprise placement tracking.",
        "default_tool": ("Master Reference Meter, Digital Calipers & Assessor Kit", "tool", "low", "$25 – $40 (₦38,000 – ₦60,000)"),
    },
}


def resolve_profile(course: RoadmapCourse) -> dict:
    haystack = f"{course.title} {course.sub_category} {course.pillar}".lower()
    for key in ("energy", "marine_aero", "automotive_plant", "ict_security", "agro_beauty", "pedagogy_heutagogy"):
        profile = DOMAIN_PROFILES[key]
        if any(kw in haystack for kw in profile["keywords"]):
            return profile
    return DOMAIN_PROFILES["automotive_plant"]


class Command(BaseCommand):
    help = "Sync live Tier 1 TradeCourses into RoadmapCourse and attach 8-Stakeholder Course Blueprints to all tracks."

    @transaction.atomic
    def handle(self, *args, **options):
        oem_partner = PartnerOrganization.objects.filter(slug="open-oem-alliance").first()
        safety_board = PartnerOrganization.objects.filter(slug="occupational-safety-review-board").first()

        # 1. Sync live Tier 1 TradeCourses into RoadmapCourse so live catalog courses are represented
        synced_count = 0
        for tc in TradeCourse.objects.select_related("category").filter(tier="tier_1"):
            base_title = tc.title.split("—")[0].strip() if "—" in tc.title else tc.title.strip()
            slug = slugify(base_title)[:255]
            if not slug:
                continue
            _, created = RoadmapCourse.objects.get_or_create(
                slug=slug,
                defaults={
                    "pillar": "vocational",
                    "sub_category": tc.category.name if tc.category else "Vocational & Trade",
                    "title": base_title,
                    "summary": tc.description[:400],
                    "trade_outcome": tc.credential_awarded or f"Certified {base_title} Practitioner",
                    "search_synonyms": f"{base_title.lower()}, {tc.category.name.lower() if tc.category else ''}",
                    "duration_hours": tc.duration_hours or 24,
                    "is_free_tier": True,
                    "is_low_data_friendly": True,
                    "startup_tool_cost": "low",
                    "startup_capital_estimate": "Under $35 (₦50,000)",
                    "languages_available": ["en", "fr", "es", "pt", "sw", "ar", "ig"],
                    "native_reviewed_languages": ["en", "ig"],
                    "collection_tags": ["under-50k"],
                    "development_status": "live",
                    "sponsorship_budget_usd": 1500,
                    "sponsorship_budget_ngn": 2250000,
                    "safety_endorsed_by": safety_board,
                    "linked_trade_course": tc,
                    "sponsorship_deliverables": (
                        "1. Global co-branded curriculum & QR Competency Transcript badge\n"
                        "2. Official OEM manual & tool specifications embedded across 7+ languages\n"
                        "3. Multi-regional learner cohort completion, certification & employment telemetry report"
                    ),
                },
            )
            if created:
                synced_count += 1

        # 2. Attach 8-Stakeholder Blueprint & default tool slot to every RoadmapCourse
        enriched_count = 0
        slots_added = 0
        for course in RoadmapCourse.objects.all():
            profile = resolve_profile(course)
            CourseStakeholderBlueprint.objects.update_or_create(
                roadmap_course=course,
                defaults={
                    "linked_trade_course": course.linked_trade_course,
                    "operator_daily_sop": profile["operator_sop"],
                    "operator_operating_limits": profile["operator_limits"],
                    "maintenance_preventive_schedule": profile["maint_sched"],
                    "maintenance_diagnostic_workflow": profile["maint_diag"],
                    "safety_ppe_matrix": profile["safety_ppe"],
                    "safety_loto_and_emergency": profile["safety_loto"],
                    "oem_engineering_standards": (
                        f"{course.oem_manual_reference or profile['oem_std']} — {profile['oem_std']}"
                    ),
                    "oem_warranty_and_co_branding": profile["oem_warranty"],
                    "toolmaker_instrument_specs": profile["tool_spec"],
                    "toolmaker_calibration_rules": profile["tool_cal"],
                    "marketer_spare_parts_bom": profile["bom"],
                    "marketer_starter_kit_bundle": profile["starter_kit"],
                    "trainer_hub_lab_requirements": profile["hub_lab"],
                    "trainer_practical_grading_rubric": profile["hub_rubric"],
                    "employer_verified_kpis": profile["kpis"],
                },
            )
            enriched_count += 1

            if not course.equipment_slots.exists():
                eq_name, slot_type, cost_tier, price_disp = profile["default_tool"]
                SponsoredEquipmentSlot.objects.create(
                    roadmap_course=course,
                    trade_course=course.linked_trade_course,
                    slot_type=slot_type,
                    equipment_name=eq_name,
                    technical_spec=profile["tool_spec"],
                    cost_tier=cost_tier,
                    estimated_price_display=price_disp,
                    sponsor_brand=oem_partner,
                    order=1,
                )
                slots_added += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Stakeholder Blueprints built: {synced_count} live TradeCourses synced, "
                f"{enriched_count} RoadmapCourses enriched with 8-Stakeholder Blueprints ({slots_added} tool slots added)."
            )
        )