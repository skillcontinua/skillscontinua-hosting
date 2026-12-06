# C:\hosting\skillscontinua_hosting\partnerships\management\commands\seed_partnerships_and_roadmap.py
from django.core.management.base import BaseCommand
from django.db import transaction

from assessments.models import Certificate, CompetencyTranscript, Quiz, UserProgress
from commerce.models import Enrollment, PriceTier
from partnerships.models import (
    DonorCohortVoucher,
    PartnerOrganization,
    RoadmapCourse,
    SponsoredEquipmentSlot,
    TrainingHub,
)
from vocational.models import TradeCourse, TradeGlossaryTerm, TradeModule


class Command(BaseCommand):
    help = "Deduplicate Laptop & PC Repair courses and seed Global Partnerships, Multi-Regional Hubs & Phased 318-Course Roadmap."

    @transaction.atomic
    def handle(self, *args, **options):
        self._deduplicate_laptop_repair()
        partners = self._seed_partners()
        self._seed_global_hubs()
        self._seed_roadmap_and_tools(partners)
        self.stdout.write(
            self.style.SUCCESS(
                "Successfully deduplicated Laptop/PC Repair and seeded Global Partnerships & Phased Roadmap."
            )
        )

    def _deduplicate_laptop_repair(self):
        dupes = list(
            TradeCourse.objects.filter(title__icontains="Laptop")
            .filter(title__icontains="Repair")
            .order_by("id")
        )
        if len(dupes) <= 1:
            self.stdout.write("No duplicate Laptop & PC Repair courses found.")
            return

        primary = dupes[0]
        for extra in dupes[1:]:
            TradeModule.objects.filter(trade_course=extra).update(trade_course=primary)
            TradeGlossaryTerm.objects.filter(course=extra).update(course=primary)
            Quiz.objects.filter(trade_course=extra).update(trade_course=primary)
            PriceTier.objects.filter(trade_course=extra).delete()

            for model_cls in (Enrollment, UserProgress, Certificate, CompetencyTranscript):
                for obj in model_cls.objects.filter(trade_course=extra):
                    obj.trade_course = primary
                    try:
                        obj.save()
                    except Exception:
                        obj.delete()

            extra.delete()
        self.stdout.write(
            f"Merged {len(dupes) - 1} duplicate Laptop/PC Repair card(s) into '{primary.title}'."
        )

    def _seed_partners(self):
        oem_slot, _ = PartnerOrganization.objects.get_or_create(
            slug="open-oem-alliance",
            defaults={
                "name": "Global OEM Equipment Alliance (Open for Brand Sponsorship)",
                "partner_type": "oem",
                "country_or_region": "Africa • Latin America • MENA • Asia • Oceania",
                "description": "Co-branded technical curriculum, official OEM manual integration, and diagnostic kit sponsorship across emerging markets.",
                "featured_order": 1,
            },
        )
        safety_slot, _ = PartnerOrganization.objects.get_or_create(
            slug="occupational-safety-review-board",
            defaults={
                "name": "International Occupational Safety, Red Cross & Hazard Review Consortium",
                "partner_type": "safety_body",
                "country_or_region": "Global Emerging Markets",
                "description": "Co-reviews mandatory Hazards, PPE, First Aid, and Lockout/Tagout modules across technical trades.",
                "featured_order": 2,
            },
        )
        donor_slot, _ = PartnerOrganization.objects.get_or_create(
            slug="tvet-youth-skills-fund",
            defaults={
                "name": "Global South TVET, Clean Energy & Agribusiness Cohort Fund",
                "partner_type": "donor",
                "country_or_region": "Africa • Latin America • Middle East • Asia • Oceania",
                "description": "Funds multi-regional learner cohorts and verifiable Tier 2/3 practical credentials.",
                "featured_order": 3,
            },
        )
        return {"oem": oem_slot, "safety": safety_slot, "donor": donor_slot}

    def _seed_global_hubs(self):
        # Replace old localized slug if present
        TrainingHub.objects.filter(slug="umuahia-pilot-technical-hub").delete()

        hubs = [
            {
                "slug": "west-africa-aba-umuahia-anchor-hub",
                "name": "West Africa Anchor Hub — Aba & Umuahia Industrial Corridor",
                "city": "Aba / Umuahia",
                "state_or_region": "West Africa",
                "country": "Nigeria",
                "hub_type": "pilot_hub",
                "trades_supported": "Solar & Inverters, CCTV & Networking, Phone & Laptop Repair, Generator & Motorcycle Maintenance, Agro-Tech",
                "donated_equipment_list": "Solar MPPT test benches, True-RMS multimeters, hot-air SMD rework stations, CCTV PoE test kits (Open for OEM Demo Kit Donations)",
                "learner_capacity": 100,
            },
            {
                "slug": "east-southern-africa-regional-hub",
                "name": "East & Southern Africa Regional Partner Hub (Swahili / English Track)",
                "city": "Nairobi / Dar es Salaam / Lusaka",
                "state_or_region": "East & Southern Africa",
                "country": "Kenya / Tanzania / Zambia",
                "hub_type": "polytechnic",
                "trades_supported": "Off-Grid Solar, Mini-Hydro, Agro-Processing, Mobile/PC Repair & Automotive Diagnostics",
                "donated_equipment_list": "Open for Regional Polytechnic, NGO & OEM Equipment Partner Hosting",
                "learner_capacity": 250,
            },
            {
                "slug": "latin-america-caribbean-regional-hub",
                "name": "Latin America & Caribbean Partner Hub (Español / Português Track)",
                "city": "Bogotá / Lima / São Paulo",
                "state_or_region": "Latin America",
                "country": "Colombia / Peru / Brazil",
                "hub_type": "workshop",
                "trades_supported": "Solar PV & Inverters, Drones & CCTV, Marine Outboard & Small Engine Maintenance, Aquaculture",
                "donated_equipment_list": "Open for LATAM Technical Institutes, Distributors & Clean-Energy Donors",
                "learner_capacity": 250,
            },
            {
                "slug": "mena-asia-oceania-regional-hub",
                "name": "MENA, Asia & Oceania Partner Hub (Arabic / English / Regional Tracks)",
                "city": "Amman / Manila / Jakarta / Suva",
                "state_or_region": "Middle East, Asia & Oceania",
                "country": "Regional Network",
                "hub_type": "polytechnic",
                "trades_supported": "Hybrid Solar & Cooling, Marine Propulsion, Micro-Hydro, ICT Hardware & Commercial Poultry/Fishery",
                "donated_equipment_list": "Open for International Development Agencies, OEMs & Regional Trade Associations",
                "learner_capacity": 250,
            },
        ]
        for h in hubs:
            TrainingHub.objects.update_or_create(
                slug=h["slug"],
                defaults={**h, "is_active": True},
            )

    def _seed_roadmap_and_tools(self, partners):
        courses_data = [
            {
                "pillar": "vocational",
                "sub_category": "Solar & Renewable Energy",
                "title": "Solar PV, Hybrid Inverter & LiFePO4 Battery Installation",
                "slug": "solar-pv-hybrid-inverter-installation",
                "summary": "Complete load sizing, roof/ground mounting, MPPT charge controller wiring, hybrid inverter commissioning, and fault diagnostics.",
                "trade_outcome": "Certified Solar & Inverter Installation Technician",
                "search_synonyms": "solar panel, inverter repair, lithium battery, off-grid power, photovoltaic",
                "duration_hours": 24,
                "startup_tool_cost": "medium",
                "startup_capital_estimate": "$45 – $80 (₦65,000 – ₦120,000)",
                "collection_tags": ["solar-careers", "new-operator"],
                "development_status": "live",
                "sponsorship_budget_ngn": 2500000,
                "sponsorship_budget_usd": 1650,
                "oem_manual_reference": "IEC 62446-1 PV Commissioning & Hybrid Inverter OEM Spec",
                "native_reviewed_languages": ["en", "fr", "es", "ig"],
                "tools": [
                    ("True-RMS AC/DC Clamp Meter (600V)", "diagnostic", "medium", "$20 – $30 (₦28,000 – ₦45,000)"),
                    ("MC4 Solar Crimping & Stripping Toolkit", "tool", "low", "$12 – $18 (₦18,000 – ₦25,000)"),
                    ("Insulated 1000V VDE Gloves & DC Lockout Tag", "ppe_safety", "low", "$8 – $12 (₦12,000 – ₦18,000)"),
                ],
            },
            {
                "pillar": "vocational",
                "sub_category": "Security & Surveillance Systems",
                "title": "CCTV, IP Networking, NVR & Perimeter Security Deployment",
                "slug": "cctv-ip-networking-security-deployment",
                "summary": "Analog HD & PoE IP camera installation, Cat6 crimping, NVR storage sizing, solar CCTV setups, and mobile remote viewing.",
                "trade_outcome": "Commercial & Residential CCTV Security Installer",
                "search_synonyms": "security camera, hikvision, dahua, NVR, DVR, surveillance installer",
                "duration_hours": 16,
                "startup_tool_cost": "low",
                "startup_capital_estimate": "Under $35 (₦50,000)",
                "collection_tags": ["under-50k", "new-operator"],
                "development_status": "live",
                "sponsorship_budget_ngn": 1800000,
                "sponsorship_budget_usd": 1200,
                "oem_manual_reference": "ONVIF Profile S/G & PoE IEEE 802.3af/at Standard",
                "native_reviewed_languages": ["en", "es", "ig"],
                "tools": [
                    ("RJ45 Pass-Through Crimper & PoE Cable Tester", "tool", "low", "$10 – $15 (₦15,000 – ₦22,000)"),
                    ("Portable CCTV BNC/IP Wrist Test Monitor", "diagnostic", "medium", "$38 – $58 (₦55,000 – ₦85,000)"),
                ],
            },
            {
                "pillar": "cybergogy",
                "sub_category": "Electronics & Hardware Repair",
                "title": "Smartphone, Tablet & Motherboard Micro-Soldering Repair",
                "slug": "smartphone-tablet-microsoldering-repair",
                "summary": "Screen/battery replacement, charging IC diagnostics, DC power supply current-draw fault tracing, and software flashing.",
                "trade_outcome": "Mobile Hardware & Board-Level Repair Technician",
                "search_synonyms": "phone repair, screen replacement, charging port, iphone android repair",
                "duration_hours": 20,
                "startup_tool_cost": "low",
                "startup_capital_estimate": "Under $35 (₦50,000)",
                "collection_tags": ["under-50k"],
                "development_status": "live",
                "sponsorship_budget_ngn": 2000000,
                "sponsorship_budget_usd": 1350,
                "oem_manual_reference": "IPC-7711/7721 Rework & ESD ANSI/ESD S20.20 Standard",
                "native_reviewed_languages": ["en", "sw", "ig"],
                "tools": [
                    ("2-in-1 Hot Air Rework & Temperature-Controlled Soldering Station", "tool", "low", "$22 – $32 (₦32,000 – ₦48,000)"),
                    ("Anti-Static ESD Mat, Wrist Strap & Precision Screwdriver Kit", "ppe_safety", "low", "$8 – $12 (₦12,000 – ₦16,000)"),
                ],
            },
            {
                "pillar": "cybergogy",
                "sub_category": "Electronics & Hardware Repair",
                "title": "Laptop & Desktop PC Diagnostics, Board Repair & OS Recovery",
                "slug": "laptop-desktop-pc-diagnostics-repair",
                "summary": "Unified hardware troubleshooting, BIOS recovery, RAM/SSD upgrades, power-rail schematic tracing, and thermal servicing.",
                "trade_outcome": "Computer Hardware & IT Support Specialist",
                "search_synonyms": "laptop repair, computer engineer, PC technician, motherboard, BIOS",
                "duration_hours": 22,
                "startup_tool_cost": "low",
                "startup_capital_estimate": "Under $35 (₦50,000)",
                "collection_tags": ["under-50k"],
                "development_status": "live",
                "sponsorship_budget_ngn": 2000000,
                "sponsorship_budget_usd": 1350,
                "oem_manual_reference": "CompTIA A+ Hardware & ATX Power Diagnostics Spec",
                "native_reviewed_languages": ["en", "fr", "ig"],
                "tools": [
                    ("USB-C / ATX Power Supply Tester & Digital Multimeter", "diagnostic", "low", "$11 – $16 (₦16,000 – ₦24,000)"),
                ],
            },
            {
                "pillar": "vocational",
                "sub_category": "Automotive & Small Engines",
                "title": "Generator & Motorcycle Maintenance, Carburetor & Alternator Servicing",
                "slug": "generator-motorcycle-maintenance-servicing",
                "summary": "Preventive maintenance, valve clearance, AVR/alternator servicing, carburetor tuning, and safe exhaust/fuel handling.",
                "trade_outcome": "Small Engine, Generator & Motorcycle Mechanic",
                "search_synonyms": "generator mechanic, genset repair, motorcycle mechanic, bike repair, small engine",
                "duration_hours": 24,
                "startup_tool_cost": "low",
                "startup_capital_estimate": "Under $35 (₦50,000)",
                "collection_tags": ["under-50k", "new-operator"],
                "development_status": "priority_build",
                "sponsorship_budget_ngn": 2200000,
                "sponsorship_budget_usd": 1450,
                "oem_manual_reference": "4-Stroke Air-Cooled Engine & AVR Service Manual",
                "native_reviewed_languages": ["en", "sw", "ig"],
                "tools": [
                    ("Metric Socket & Torque Wrench Mechanic Set (46-Piece)", "tool", "low", "$15 – $24 (₦22,000 – ₦35,000)"),
                    ("Feeler Gauge, Compression Tester & Spark Plug Diagnostic Kit", "diagnostic", "low", "$10 – $14 (₦14,000 – ₦20,000)"),
                ],
            },
            {
                "pillar": "vocational",
                "sub_category": "Agro-Industry & Food Security",
                "title": "Commercial Poultry, Fishery, Piggery & Apiculture Systems Management",
                "slug": "commercial-poultry-catfish-aquaculture-management",
                "summary": "Farm biosecurity, feed conversion optimization, water pH/dissolved oxygen testing, brooding temperature control, and enterprise accounting.",
                "trade_outcome": "Commercial Livestock, Aquaculture & Apiculture Operator",
                "search_synonyms": "fish farming, aquaculture, broiler poultry, piggery, beekeeping, apiculture, agro business",
                "duration_hours": 20,
                "startup_tool_cost": "low",
                "startup_capital_estimate": "Under $35 (₦50,000)",
                "collection_tags": ["under-50k"],
                "development_status": "priority_build",
                "sponsorship_budget_ngn": 1800000,
                "sponsorship_budget_usd": 1200,
                "oem_manual_reference": "FAO Aquaculture Biosecurity & Livestock Management Guidelines",
                "native_reviewed_languages": ["en", "pt", "sw", "ig"],
                "tools": [
                    ("Digital Water pH, TDS & Temperature Pond Meter", "diagnostic", "low", "$10 – $18 (₦15,000 – ₦25,000)"),
                ],
            },
            {
                "pillar": "andragogy",
                "sub_category": "Beauty, Grooming & Salon Enterprise",
                "title": "Professional Barbering, Hair Styling, Skin Hygiene & Salon Business",
                "slug": "professional-barbering-beauty-salon-enterprise",
                "summary": "Clipper zero-gapping & blade sterilization, skin/scalp sanitation, chemical safety, client retention, and micro-salon pricing.",
                "trade_outcome": "Certified Salon & Grooming Studio Entrepreneur",
                "search_synonyms": "barber shop, hair salon, makeup, beauty business, cosmetology",
                "duration_hours": 15,
                "startup_tool_cost": "low",
                "startup_capital_estimate": "Under $35 (₦50,000)",
                "collection_tags": ["under-50k"],
                "development_status": "priority_build",
                "sponsorship_budget_ngn": 1500000,
                "sponsorship_budget_usd": 1000,
                "oem_manual_reference": "WHO Salon Infection Control & Clipper Maintenance Protocol",
                "native_reviewed_languages": ["en", "fr", "es", "ig"],
                "tools": [
                    ("Cordless Rotary Clipper Kit & UV Sterilizer Box", "starter_kit", "low", "$24 – $32 (₦35,000 – ₦48,000)"),
                ],
            },
            {
                "pillar": "vocational",
                "sub_category": "Automotive, Heavy Plant & Diagnostics",
                "title": "Modern OBD-II Automotive Diagnostics, Heavy Plant & Hydraulic Maintenance",
                "slug": "obd2-automotive-heavy-plant-hydraulics",
                "summary": "CAN-bus fault code diagnostics, diesel common-rail inspection, earthmover/plant hydraulic safety, and preventive fleet care.",
                "trade_outcome": "Automotive & Heavy Plant Diagnostic Technician",
                "search_synonyms": "car scanner, OBD2, caterpillar, tractor mechanic, diesel mechanic, heavy machinery",
                "duration_hours": 40,
                "startup_tool_cost": "high",
                "startup_capital_estimate": "$200+ (Partner Hub Demo Kit)",
                "collection_tags": ["new-operator"],
                "development_status": "seeking_sponsor",
                "sponsorship_budget_ngn": 4500000,
                "sponsorship_budget_usd": 3000,
                "requires_regulator_signoff": True,
                "oem_manual_reference": "SAE J1939 Heavy-Duty Diagnostics & ISO 4413 Hydraulic Safety",
                "native_reviewed_languages": ["en"],
                "tools": [
                    ("Bi-Directional OBD-II & J1939 Heavy-Duty Diagnostic Tablet", "diagnostic", "high", "OEM Sponsor Demo Unit"),
                ],
            },
            {
                "pillar": "vocational",
                "sub_category": "Power Generation (Mini-Hydro & Flywheel)",
                "title": "Micro/Mini-Hydro Turbine & Flywheel Kinetic Power Plant Operation",
                "slug": "mini-hydro-flywheel-power-plant-operation",
                "summary": "Run-of-river penstock & Pelton/Crossflow turbine maintenance, flywheel kinetic storage balancing, and microgrid protection.",
                "trade_outcome": "Community Mini-Hydro & Kinetic Power Plant Operator",
                "search_synonyms": "hydro power, water turbine, flywheel energy, microgrid operator",
                "duration_hours": 36,
                "startup_tool_cost": "high",
                "startup_capital_estimate": "Institutional / Community Plant",
                "collection_tags": ["solar-careers", "new-operator"],
                "development_status": "seeking_sponsor",
                "sponsorship_budget_ngn": 5000000,
                "sponsorship_budget_usd": 3300,
                "requires_regulator_signoff": True,
                "oem_manual_reference": "IEC 61116 Small Hydroelectric Electromechanical Guide",
                "native_reviewed_languages": ["en"],
                "tools": [
                    ("Vibration Analyzer, Tachometer & Three-Phase Power Quality Logger", "diagnostic", "high", "OEM Sponsor Demo Unit"),
                ],
            },
            {
                "pillar": "vocational",
                "sub_category": "Marine & Aeronautics Maintenance",
                "title": "Marine Propulsion & Unmanned/Light Aeronautics Maintenance Basics",
                "slug": "marine-propulsion-aeronautics-maintenance-basics",
                "summary": "Marine outboard/inboard cooling & corrosion servicing, UAV/drone airframe & ESC diagnostics, and aviation safety compliance.",
                "trade_outcome": "Marine & Drone/Light-Airframe Maintenance Technician",
                "search_synonyms": "boat engine, outboard motor, drone repair, UAV technician, aviation",
                "duration_hours": 40,
                "startup_tool_cost": "high",
                "startup_capital_estimate": "Institutional / Regional Hub Lab",
                "collection_tags": ["new-operator"],
                "development_status": "seeking_sponsor",
                "sponsorship_budget_ngn": 5500000,
                "sponsorship_budget_usd": 3600,
                "requires_regulator_signoff": True,
                "oem_manual_reference": "IMO Marine Engine Maintenance & ICAO UAS Safety Standards",
                "native_reviewed_languages": ["en"],
                "tools": [
                    ("Marine Compression Gauge & UAV ESC/Motor Thrust Test Bench", "machinery", "high", "OEM Sponsor Demo Unit"),
                ],
            },
            {
                "pillar": "pedagogy",
                "sub_category": "Technical Instruction & TVET Delivery",
                "title": "Workshop Instructor Methodology, Practical Grading & Safety Supervision",
                "slug": "workshop-instructor-methodology-safety-supervision",
                "summary": "Trains master artisans and technical instructors across partner hubs to run Tier 2 hands-on practical assessments and LOTO safety.",
                "trade_outcome": "Accredited SkillsContinua Hub Instructor",
                "search_synonyms": "trainer course, TVET teacher, workshop instructor, assessor",
                "duration_hours": 12,
                "startup_tool_cost": "low",
                "startup_capital_estimate": "Under $35 (₦50,000)",
                "collection_tags": ["under-50k"],
                "development_status": "live",
                "sponsorship_budget_ngn": 1200000,
                "sponsorship_budget_usd": 800,
                "native_reviewed_languages": ["en", "fr", "es", "ig"],
                "tools": [],
            },
            {
                "pillar": "heutagogy",
                "sub_category": "R&D, Reverse Engineering & Local Fabrication",
                "title": "Self-Directed Fault Reverse-Engineering & Spare-Part Prototyping",
                "slug": "self-directed-fault-reverse-engineering-fabrication",
                "summary": "Capstone track for senior technicians diagnosing imported machinery and fabricating durable mechanical/electronic spare parts.",
                "trade_outcome": "Master Field Diagnostics & R&D Lead",
                "search_synonyms": "fabrication, reverse engineering, master technician, R&D",
                "duration_hours": 30,
                "startup_tool_cost": "medium",
                "startup_capital_estimate": "$55 – $135 (₦80,000 – ₦200,000)",
                "collection_tags": ["new-operator"],
                "development_status": "seeking_sponsor",
                "sponsorship_budget_ngn": 2500000,
                "sponsorship_budget_usd": 1650,
                "native_reviewed_languages": ["en"],
                "tools": [],
            },
        ]

        for item in courses_data:
            tools = item.pop("tools", [])
            linked_tc = TradeCourse.objects.filter(
                title__icontains=item["title"].split(",")[0].split("&")[0].strip()
            ).first()
            course, _ = RoadmapCourse.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    **item,
                    "safety_endorsed_by": partners["safety"],
                    "linked_trade_course": linked_tc,
                    "sponsorship_deliverables": (
                        "1. Global co-branded curriculum & QR Competency Transcript badge\n"
                        "2. Official OEM manual & tool specifications embedded across 7+ languages\n"
                        "3. Multi-regional learner cohort completion, certification & employment telemetry report"
                    ),
                },
            )

            for idx, (eq_name, slot_type, cost_tier, price_disp) in enumerate(tools, start=1):
                SponsoredEquipmentSlot.objects.get_or_create(
                    roadmap_course=course,
                    equipment_name=eq_name,
                    defaults={
                        "trade_course": linked_tc,
                        "slot_type": slot_type,
                        "technical_spec": f"Field specification aligned with {course.oem_manual_reference or course.title}",
                        "cost_tier": cost_tier,
                        "estimated_price_display": price_disp,
                        "sponsor_brand": partners["oem"],
                        "order": idx,
                    },
                )

        DonorCohortVoucher.objects.get_or_create(
            code="GLOBAL100",
            defaults={
                "funder": partners["donor"],
                "cohort_name": "Global Emerging Markets 100-Learner Benchmark Cohort",
                "target_region": "Africa • Latin America • Middle East • Asia • Oceania",
                "seats_funded": 100,
                "tier_unlocked": "tier_2",
                "is_active": True,
            },
        )