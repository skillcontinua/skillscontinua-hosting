from django.core.management.base import BaseCommand
from django.db import transaction

from assessments.models import Question, Quiz
from partnerships.models import RoadmapCourse, SponsoredEquipmentSlot
from vocational.models import (
    TradeCategory,
    TradeCourse,
    TradeGlossaryTerm,
    TradeLesson,
    TradeModule,
)


def _filter_fields(model_cls, defaults_dict):
    valid = {
        f.name
        for f in model_cls._meta.get_fields()
        if getattr(f, "concrete", False) and not f.many_to_many
    }
    return {k: v for k, v in defaults_dict.items() if k in valid}


class Command(BaseCommand):
    help = "Seeds the 3-Tier Solar PV Installation, Inverter Sizing & Off-Grid Battery Maintenance Track."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="solar-pv-offgrid-energy",
            defaults=_filter_fields(
                TradeCategory,
                {
                    "name": "Solar PV Installation, Inverter Sizing & Off-Grid Battery Maintenance",
                    "description": (
                        "Hands-on renewable energy technician pathway covering DC/AC electrical safety, energy load "
                        "audits, PV string sizing, MPPT charge controller & hybrid inverter commissioning, "
                        "tubular/LiFePO4 battery bank care, earthing/surge protection, and fault diagnostics."
                    ),
                    "icon_class": "bi-sun",
                },
            ),
        )

        tiers_spec = [
            {
                "slug": "solar-pv-offgrid-t1",
                "title": "Tier 1: Solar PV Fundamentals, DC Safety & Rooftop Mounting",
                "tier": "tier_1",
                "hours": 24,
                "description": (
                    "Build safe, weatherproof solar PV arrays and basic 12V/24V off-grid systems: master DC arc "
                    "safety, series vs. parallel panel wiring, MC4 crimping, roof rail mounting, and battery-first "
                    "MPPT controller startup."
                ),
                "safety": (
                    "High-Voltage DC & Rooftop Fall Safety: Wear insulated gloves and non-conductive footwear; "
                    "cover PV panels with opaque tarps before termination; never disconnect MC4 plugs under load; "
                    "and use fall-arrest harnesses on pitched roofs."
                ),
                "tools": (
                    "True-RMS Clamp Multimeter (DC/AC), Ratcheting MC4 Crimper & Spanners, Insulated Screwdriver Set, "
                    "PV Wire Stripper, Torque Wrench, Compass/Tilt Clinometer, PPE Harness & Insulated Gloves"
                ),
                "field_tips": (
                    "Always connect the battery bank to the MPPT charge controller BEFORE connecting the solar array—"
                    "connecting live PV panels first can damage auto-sensing 12V/24V/48V controllers."
                ),
                "modules": [
                    (
                        "Module 1: DC Electrical Safety, Solar Irradiance & Series/Parallel Array Wiring",
                        [
                            (
                                "1.1 DC Arc Hazards, PPE & Isolation Lockout",
                                "Identify live DC open-circuit voltage (Voc) hazards, isolate PV strings safely, and apply "
                                "lockout/tagout discipline before touching conductors.",
                                "1. Measure string Voc and verify polarity with a True-RMS multimeter before closing breakers.\n"
                                "2. Install a dedicated DC isolator switch and fuse/breaker on both PV and battery lines.\n"
                                "3. Never unplug MC4 connectors while current is flowing.\n"
                                "Trap: Treating DC arcs like AC—DC arcs do not cross zero and sustain intense heat.",
                            ),
                            (
                                "1.2 Series vs. Parallel Panel Configurations & MC4 Crimping",
                                "Wire solar modules in series to boost voltage or parallel to boost current while keeping "
                                "string Voc safely below the MPPT controller's cold-weather maximum limit.",
                                "1. Series connection: (+) to (-) adds Voltage while Current (Amps) stays constant.\n"
                                "2. Parallel connection: (+) to (+) and (-) to (-) adds Current while Voltage stays constant.\n"
                                "3. Crimp MC4 pins with a dedicated ratcheting crimper and perform a tug test.\n"
                                "Trap: Crimping MC4 pins with standard pliers, causing high-resistance junction fires.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Roof Mounting, Tilt Orientation & Battery-First MPPT Commissioning",
                        [
                            (
                                "2.1 Array Orientation, Shading Elimination & Weatherproof Roof Penetrations",
                                "Align PV rails toward true south (in Northern Hemisphere) at optimal tilt angle, avoid "
                                "chimney/tree shading, and seal roof brackets against monsoon leaks.",
                                "1. Set tilt angle between 10° and 15° for tropical latitudes to aid self-cleaning.\n"
                                "2. Ensure zero partial shading across any cell between 9:00 AM and 4:00 PM.\n"
                                "3. Apply EPDM rubber washers and polyurethane sealant on all roof penetrations.\n"
                                "Trap: Allowing even 10% shade on one corner of a series string, collapsing total output.",
                            ),
                            (
                                "2.2 MPPT Charge Controller Wiring & Safe Startup Sequence",
                                "Execute the mandatory battery-first startup order and configure Bulk, Absorption, and "
                                "Float charging voltages to match the installed battery chemistry.",
                                "1. Step 1: Connect Battery Bank -> DC Fuse -> MPPT Controller (verify LCD voltage).\n"
                                "2. Step 2: Select battery chemistry profile (Tubular Flooded, AGM/Gel, or LiFePO4).\n"
                                "3. Step 3: Close PV DC Isolator and verify MPPT tracking current.\n"
                                "Trap: Leaving default lead-acid equalization enabled on a Lithium Iron Phosphate (LiFePO4) bank.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "What is the mandatory connection sequence when commissioning an MPPT solar charge controller?",
                        "Connect the Battery Bank first so the controller detects system voltage, then connect the PV Solar Array",
                        "Connect the live PV Solar Array first, then connect the Battery Bank",
                        "Turn on all heavy AC inductive loads before connecting batteries",
                        "Short-circuit the PV wires to test spark strength",
                        "A",
                        "Connecting the battery first lets auto-sensing controllers lock onto 12V/24V/48V before high-voltage PV arrives.",
                    ),
                    (
                        "When two identical 400W (40V, 10A) solar panels are wired in SERIES, what is the combined output?",
                        "80V and 10A (800W)",
                        "40V and 20A (800W)",
                        "80V and 20A (1600W)",
                        "20V and 5A (100W)",
                        "A",
                        "Series wiring sums voltage (40V + 40V = 80V) while current remains equal to one panel (10A).",
                    ),
                ],
            },
            {
                "slug": "solar-pv-offgrid-t2",
                "title": "Tier 2: Load Auditing, Battery Bank Sizing & Hybrid Inverter Integration",
                "tier": "tier_2",
                "hours": 28,
                "description": (
                    "Design complete residential, clinic, and small-business solar installations: conduct appliance "
                    "watt-hour audits, size inverter surge capacity, calculate battery bank Ah, and prevent DC voltage drop."
                ),
                "safety": (
                    "AC/DC Interlock & Battery Energy Controls: Install mechanical/automatic AC transfer interlocks "
                    "to prevent back-feeding utility grids; use insulated wrenches on battery busbars; and install "
                    "Class-T/ANL main battery fuses within 30cm of the positive terminal."
                ),
                "tools": (
                    "AC/DC Clamp Meter, Hydraulic Lug Crimper (16mm²–50mm²), Heat-Shrink Tubing & Heat Gun, "
                    "Socket Torque Set, Load Audit Worksheet"
                ),
                "field_tips": (
                    "Inductive motors (fridges, freezers, water pumps) draw 3× to 5× their running wattage at startup—"
                    "always size the pure-sine-wave inverter for peak surge current, not steady-state watts alone."
                ),
                "modules": [
                    (
                        "Module 1: Appliance Energy Audits, Inverter Sizing & Battery Autonomy Design",
                        [
                            (
                                "1.1 Daily Watt-Hour (Wh) Energy Audit & Surge Load Calculation",
                                "Measure real appliance power consumption with a clamp meter, separate resistive from "
                                "inductive surge loads, and compute total daily Wh demand.",
                                "1. Multiply each appliance's Watts × Daily Operating Hours and sum for Total Daily Wh.\n"
                                "2. Identify highest motor startup surge (e.g., 200W compressor = ~900W startup surge).\n"
                                "3. Size Pure Sine Wave Inverter at >= 1.3× continuous load plus peak surge headroom.\n"
                                "Trap: Using a modified-sine-wave inverter on fridge compressors or sensitive electronics.",
                            ),
                            (
                                "1.2 Battery Bank Sizing (Tubular Lead-Acid vs. LiFePO4 Depth of Discharge)",
                                "Calculate required Amp-Hours (Ah) and select 24V or 48V bus architecture for systems "
                                "above 2.5kVA to keep DC currents manageable.",
                                "1. Battery Ah = (Daily Wh × Days of Autonomy) / (System Voltage × Max DoD).\n"
                                "2. Apply 50% max DoD for Tubular/AGM lead-acid and 80% max DoD for LiFePO4.\n"
                                "3. Upgrade to 48V bus for >= 3.5kVA inverters to halve cable current.\n"
                                "Trap: Draining lead-acid batteries to 90% DoD nightly, destroying cycle life in 6 months.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Heavy DC Cable Sizing, Busbars & Hybrid Inverter AC Distribution",
                        [
                            (
                                "2.1 DC Voltage Drop Limits & Hydraulic Lug Crimping",
                                "Select heavy copper battery cables (25mm²–50mm²) to keep voltage drop below 2% and "
                                "eliminate hot-spot terminal resistance.",
                                "1. Keep battery-to-inverter cables under 1.5 meters and matched in equal length.\n"
                                "2. Crimp copper ring lugs with a hydraulic crimper and seal with adhesive heat-shrink.\n"
                                "3. Torque battery terminal bolts to manufacturer specification.\n"
                                "Trap: Loose battery nuts causing arcing, melted lead posts, and low-voltage inverter shutdowns.",
                            ),
                            (
                                "2.2 Hybrid Inverter AC Input/Output Protection, Earthing & Surge Arrestors",
                                "Wire AC input breakers, AC critical-load distribution boards, DC/AC Surge Protective "
                                "Devices (SPDs), and copper earth bonding.",
                                "1. Separate essential backup loads (lights, router, POS, fridge) from heavy non-essential loads.\n"
                                "2. Install Type-2 DC SPD on PV input and AC SPD on inverter output.\n"
                                "3. Bond PV mounting rails, inverter chassis, and earth rod securely.\n"
                                "Trap: Bonding inverter AC output neutral directly to grid neutral on non-isolated units.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "A clinic requires 4,800 Wh per day on a 48V LiFePO4 battery bank (80% DoD) for 1 day of autonomy. What is the minimum battery capacity in Ah?",
                        "125 Ah (4,800 Wh / (48V × 0.80))",
                        "100 Ah (4,800 Wh / 48V)",
                        "200 Ah",
                        "50 Ah",
                        "A",
                        "Battery Ah = 4,800 Wh / (48V × 0.80 DoD) = 4,800 / 38.4 = 125 Ah.",
                    ),
                    (
                        "Why should solar systems rated at 3.5kVA or higher use a 48V battery bus instead of 12V?",
                        "48V reduces DC current by 4× for the same power, minimizing cable heating, voltage drop, and breaker size",
                        "Because 12V batteries cannot power LED bulbs",
                        "Because 48V inverters do not need fuses",
                        "Because solar panels only work at 48V",
                        "A",
                        "Since Power = Volts × Amps, quadrupling voltage quarters the DC current and reduces I²R heat losses by 16×.",
                    ),
                ],
            },
            {
                "slug": "solar-pv-offgrid-t3",
                "title": "Tier 3: Solar Diagnostics, BMS Troubleshooting & Commercial O&M Enterprise",
                "tier": "tier_3",
                "hours": 26,
                "description": (
                    "Diagnose underperforming solar installations, troubleshoot LiFePO4 BMS protection trips and "
                    "sulfated lead-acid banks, and launch a recurring Solar Operations & Maintenance (O&M) service."
                ),
                "safety": (
                    "Live Fault-Finding & Chemical Safety: Wear splash goggles and baking-soda neutralizer when servicing "
                    "flooded tubular lead-acid cells; never bypass a tripped LiFePO4 BMS; and verify zero voltage before "
                    "replacing blown SPD cartridges."
                ),
                "tools": (
                    "True-RMS Clamp Meter, Hydrometer / Refractometer (for Flooded Tubular Cells), IR Thermometer, "
                    "Battery Capacity Tester, Digital O&M Inspection Checklist"
                ),
                "field_tips": (
                    "Over 60% of 'dead solar systems' are caused by a single corroded MC4 connector, tripped BMS under-voltage "
                    "lockout, or dried-out tubular battery cells—systematic multimeter testing finds the fault in 15 minutes."
                ),
                "modules": [
                    (
                        "Module 1: Systematic PV String, MPPT & Inverter Fault-Finding",
                        [
                            (
                                "1.1 String Voc/Isc Testing, Hotspot Detection & Bypass Diode Diagnostics",
                                "Isolate low-performing solar strings by comparing measured Voc and short-circuit current "
                                "(Isc) against nameplate STC ratings.",
                                "1. Measure individual string Voc; a drop of ~1/3 or ~1/2 indicates a shorted bypass diode.\n"
                                "2. Measure string Isc under clear sun with a DC clamp meter to spot high-resistance joints.\n"
                                "3. Scan junction boxes and breakers with an IR thermometer under peak load.\n"
                                "Trap: Replacing an entire inverter before checking string Voc and DC fuse continuity.",
                            ),
                            (
                                "1.2 LiFePO4 BMS Lockout Recovery & Tubular Battery Equalization",
                                "Recover over-discharged LiFePO4 batteries safely, rebalance drifted cells, and perform "
                                "controlled distilled-water maintenance on flooded tubular batteries.",
                                "1. Wake up a low-voltage tripped LiFePO4 BMS using a controlled CC/CV bench charger.\n"
                                "2. Top up flooded tubular cells ONLY with distilled/deionized water—never acid or tap water.\n"
                                "3. Inspect battery inter-cell links for white/green sulfate corrosion.\n"
                                "Trap: Adding sulfuric acid or borehole water to low tubular battery cells.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Preventive O&M Contracts & Self-Employed Solar Contracting",
                        [
                            (
                                "2.1 Quarterly Preventive Maintenance Protocol & Client Handover Pack",
                                "Execute a standardized 12-point quarterly O&M audit covering panel washing, lug torquing, "
                                "SPD indicator checks, and inverter event log review.",
                                "1. Wash panels early morning with clean water and soft squeegee (never cold water on hot glass).\n"
                                "2. Check green/red visual flags on DC and AC Surge Protective Devices.\n"
                                "3. Deliver a signed PDF health report with battery voltage and load readings.\n"
                                "Trap: Spraying cold water onto sun-baked glass panels at noon, causing thermal micro-cracks.",
                            ),
                            (
                                "2.2 Pricing Solar Installations, Warranty Reserves & Recurring O&M Retainers",
                                "Structure profitable installation quotes and annual maintenance contracts for homes, "
                                "clinics, cold-storage hubs, and retail shops.",
                                "1. Itemize PV modules, inverter, battery bank, BOS protection gear, and installation labor.\n"
                                "2. Hold a 5%–8% workmanship warranty reserve and document serial numbers.\n"
                                "3. Offer quarterly O&M retainers to every installation client.\n"
                                "Trap: Underquoting Balance-of-System (BOS) breakers, SPDs, and copper cables.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "What liquid should be used to top up low electrolyte levels in flooded tubular solar batteries?",
                        "Distilled or deionized water only",
                        "Fresh sulfuric acid",
                        "Filtered borehole or tap water",
                        "Saltwater solution",
                        "A",
                        "Only water evaporates during charging; adding acid or mineral-rich tap water permanently ruins the plates.",
                    ),
                    (
                        "When is the safest time to wash dust off rooftop solar panels with water?",
                        "Early morning or late afternoon when the glass panels are cool",
                        "At 1:00 PM under peak midday sun with cold water",
                        "Immediately after a lightning strike while breakers are closed",
                        "Never—dust increases panel efficiency",
                        "A",
                        "Pouring cold water on hot midday glass causes thermal shock and micro-cracks in solar cells.",
                    ),
                ],
            },
        ]

        lesson_media = {
            ("tier_1", "1.1"): ("vocational/diagrams/solar/t1_pv_architecture.svg", "Figure 1.1: Off-Grid Solar PV Architecture & DC Isolation Points", ""),
            ("tier_1", "1.2"): ("vocational/diagrams/solar/t1_pv_architecture.svg", "Figure 1.2: Series vs. Parallel Solar String Configuration", ""),
            ("tier_1", "2.1"): ("vocational/diagrams/solar/t1_pv_architecture.svg", "Figure 2.1: Array Tilt Orientation & Shading Clearance", ""),
            ("tier_1", "2.2"): ("vocational/diagrams/solar/t1_pv_architecture.svg", "Figure 2.2: Battery-First MPPT Controller Commissioning Sequence", ""),
            ("tier_2", "1.1"): ("vocational/diagrams/solar/t2_sizing_wiring.svg", "Figure T2-1.1: Appliance Watt-Hour Audit & Surge Sizing", ""),
            ("tier_2", "1.2"): ("vocational/diagrams/solar/t2_sizing_wiring.svg", "Figure T2-1.2: Battery Bank Ah & DoD Sizing Comparison", ""),
            ("tier_2", "2.1"): ("vocational/diagrams/solar/t2_sizing_wiring.svg", "Figure T2-2.1: DC Cable Voltage-Drop & Hydraulic Lug Standards", ""),
            ("tier_2", "2.2"): ("vocational/diagrams/solar/t2_sizing_wiring.svg", "Figure T2-2.2: Hybrid Inverter AC Protection & Surge Arrestor Layout", ""),
            ("tier_3", "1.1"): ("vocational/diagrams/solar/t3_diagnostics_bms.svg", "Figure T3-1.1: PV String Voc/Isc & Bypass Diode Diagnostics", ""),
            ("tier_3", "1.2"): ("vocational/diagrams/solar/t3_diagnostics_bms.svg", "Figure T3-1.2: LiFePO4 BMS Recovery & Tubular Battery Care", ""),
            ("tier_3", "2.1"): ("vocational/diagrams/solar/t3_diagnostics_bms.svg", "Figure T3-2.1: Quarterly Solar O&M Inspection Workflow", ""),
            ("tier_3", "2.2"): ("vocational/diagrams/solar/t3_diagnostics_bms.svg", "Figure T3-2.2: Commercial BOS Quoting & O&M Retainer Model", ""),
        }

        tier1_course = None
        for idx, spec in enumerate(tiers_spec, start=1):
            course, _ = TradeCourse.objects.update_or_create(
                slug=spec["slug"],
                defaults=_filter_fields(
                    TradeCourse,
                    {
                        "category": cat,
                        "title": spec["title"],
                        "tier": spec["tier"],
                        "duration_hours": spec["hours"],
                        "description": spec["description"],
                        "safety_guidelines": spec["safety"],
                        "required_tools": spec["tools"],
                        "field_tips_summary": spec["field_tips"],
                        "is_active": True,
                    },
                ),
            )
            if idx == 1:
                tier1_course = course

            for m_order, (mod_title, lessons) in enumerate(spec["modules"], start=1):
                mod, _ = TradeModule.objects.update_or_create(
                    trade_course=course,
                    order=m_order,
                    defaults=_filter_fields(
                        TradeModule,
                        {
                            "title": mod_title,
                            "tier": spec["tier"],
                            "summary": f"Applied solar PV engineering and off-grid energy module for {course.title}.",
                        },
                    ),
                )
                for l_order, (l_title, l_obj, l_steps) in enumerate(lessons, start=1):
                    code_prefix = l_title.split(" ", 1)[0]
                    v_path, v_cap, v_url = lesson_media.get(
                        (spec["tier"], code_prefix),
                        ("vocational/diagrams/solar/t1_pv_architecture.svg", f"Visual Guide: {l_title}", ""),
                    )
                    TradeLesson.objects.update_or_create(
                        module=mod,
                        order=l_order,
                        defaults=_filter_fields(
                            TradeLesson,
                            {
                                "title": l_title,
                                "estimated_minutes": 40,
                                "learning_objectives": l_obj,
                                "practical_walkthrough": l_steps,
                                "practice_activity": l_steps,
                                "diagram_or_visual_guide": (
                                    f"[{v_cap}]\n"
                                    f"Inspect the system schematic below and calculate real load, battery Ah, and array sizing in the Solar Sizing Lab."
                                ),
                                "visual_asset_path": v_path,
                                "visual_caption": v_cap,
                                "video_url": v_url,
                                "safety_and_traps": f"{spec['safety']}\n{l_steps}",
                            },
                        ),
                    )

            quiz, _ = Quiz.objects.update_or_create(
                trade_course=course,
                tier=spec["tier"],
                defaults=_filter_fields(
                    Quiz,
                    {
                        "title": f"{course.title} — Competency Check",
                        "quiz_type": "summative",
                        "passing_score_percent": 80,
                        "time_limit_minutes": 25,
                        "is_active": True,
                    },
                ),
            )
            for q_order, (q_text, opt_a, opt_b, opt_c, opt_d, correct, expl) in enumerate(spec["quiz"], start=1):
                Question.objects.update_or_create(
                    quiz=quiz,
                    order=q_order,
                    defaults=_filter_fields(
                        Question,
                        {
                            "text": q_text,
                            "option_a": opt_a,
                            "option_b": opt_b,
                            "option_c": opt_c,
                            "option_d": opt_d,
                            "correct_answer": correct,
                            "explanation": expl,
                        },
                    ),
                )

        glossary_entries = [
            (
                "Open-Circuit Voltage (Voc)",
                "Maximum DC voltage produced by a solar panel or series string when disconnected from a load; must never exceed the MPPT controller's max voltage rating.",
                {
                    "fr": ("Tension en circuit ouvert (Voc)", "Tension maximale d'un panneau solaire sans charge ; ne doit jamais dépasser la limite du régulateur MPPT."),
                    "es": ("Voltaje de circuito abierto (Voc)", "Voltaje máximo de un panel solar sin carga; nunca debe superar el límite del controlador MPPT."),
                    "de": ("Leerlaufspannung (Voc)", "Maximale Gleichspannung eines Solarmoduls ohne Last; darf den MPPT-Grenzwert nie überschreiten."),
                    "ha": ("Ƙarfin Wutar Bude-Da'ira (Voc)", "Mafi girman ƙarfin wutar DC da panel ke bayarwa kafin a haɗa kaya; kada ya wuce ƙarfin MPPT."),
                    "ig": ("Ọkụ Mmeghe (Voc)", "Ọkụ DC kachasị nke panel na-emepụta mgbe ejikọghị ya na ngwaọrụ; ekwesịghị ịgafe oke MPPT."),
                    "yo": ("Fóltéèjì Àìsí-Ẹrù (Voc)", "Fóltéèjì DC tó ga jù lọ tí pánẹ́lì oòrùn ń mú jáde nígbà tí kò sí ẹrù lórí rẹ̀."),
                },
            ),
            (
                "Depth of Discharge (DoD)",
                "Percentage of total battery capacity safely used before recharging (typically 50% for tubular lead-acid and 80% for LiFePO4 batteries).",
                {
                    "fr": ("Profondeur de décharge (DoD)", "Pourcentage de capacité batterie utilisable en sécurité (50 % plomb tubulaire, 80 % LiFePO4)."),
                    "es": ("Profundidad de descarga (DoD)", "Porcentaje de capacidad de batería aprovechable (50 % plomo-ácido, 80 % LiFePO4)."),
                    "de": ("Entladetiefe (DoD)", "Sicher nutzbarer Anteil der Batteriekapazität (50 % Blei-Säure, 80 % LiFePO4)."),
                    "ha": ("Zurfin Amfani da Baturi (DoD)", "Kashi na ƙarfin baturi da ya dace a yi amfani da shi kafin caji (50% Lead-Acid, 80% LiFePO4)."),
                    "ig": ("Oke Ojiji Batrị (DoD)", "Pasentị ike batrị a ga-eji tupu chajịa ya ọzọ (50% maka tubular, 80% maka LiFePO4)."),
                    "yo": ("Ìjìnlẹ̀ Lílo Bátìrì (DoD)", "Ìdá agbára bátìrì tí ó yẹ kí a lò kí a tó tún un gba agbára (50% Lead-Acid, 80% LiFePO4)."),
                },
            ),
            (
                "MPPT Charge Controller",
                "Maximum Power Point Tracking regulator that optimizes solar panel voltage-to-current conversion to charge battery banks up to 30% faster than PWM.",
                {
                    "fr": ("Régulateur de charge MPPT", "Contrôleur optimisant le point de puissance maximale des panneaux pour charger les batteries efficacement."),
                    "es": ("Controlador de carga MPPT", "Regulador que rastrea el punto de máxima potencia solar para cargar baterías con alta eficiencia."),
                    "de": ("MPPT-Laderegler", "Solarladeregler mit Maximum Power Point Tracking für optimale Energieausbeute."),
                    "ha": ("Na'urar Sarrafa Cajin MPPT", "Na'urar da ke daidaita wutar rana don cajin baturi cikin sauri da inganci."),
                    "ig": ("Nchịkwa Chajị MPPT", "Ngwaọrụ na-eme ka ike anyanwụ banye na batrị n'ụzọ kacha mma."),
                    "yo": ("Olùdarí Gbígbà-Agbára MPPT", "Ẹ̀rọ tí ń mú agbára oòrùn pọ̀ sí i láti gba bátìrì ní agbára kíákíá."),
                },
            ),
            (
                "Surge Protective Device (SPD)",
                "Safety component installed on DC PV lines and AC inverter lines to divert lightning-induced transient voltage spikes safely to earth.",
                {
                    "fr": ("Parafoudre (SPD)", "Dispositif protégeant les circuits DC et AC contre les surtensions de foudre vers la terre."),
                    "es": ("Dispositivo de protección contra sobretensiones (SPD)", "Componente que desvía picos de voltaje por rayos hacia la puesta a tierra."),
                    "de": ("Überspannungsschutzgerät (SPD)", "Schutzgerät zur Ableitung von Blitz- und Schaltüberspannungen in die Erdung."),
                    "ha": ("Na'urar Kare Walkiya (SPD)", "Na'urar da ke tura ƙarin wutar walkiya zuwa ƙasa don kare inverter da baturi."),
                    "ig": ("Ngwa Nchedo Àmụ̀mà (SPD)", "Ngwaọrụ na-achụpụ oke ọkụ àmụ̀mà gaa n'ala iji chebe inverter na batrị."),
                    "yo": ("Ẹ̀rọ Ààbò Ààrá (SPD)", "Ẹ̀rọ tí ń darí ìbúgbàù fóltéèjì ààrá lọ sínú ilẹ̀ láti dáàbò bo inverter."),
                },
            ),
        ]

        for idx_g, (term, definition, translations) in enumerate(glossary_entries, start=1):
            TradeGlossaryTerm.objects.update_or_create(
                category=cat,
                term=term[:80],
                defaults=_filter_fields(
                    TradeGlossaryTerm,
                    {
                        "trade_course": tier1_course,
                        "glossary_category": "safety",
                        "definition": definition,
                        "translations_json": translations,
                        "is_starter_term": True,
                        "order": idx_g,
                    },
                ),
            )

        roadmap_defaults = _filter_fields(
            RoadmapCourse,
            {
                "category": "Clean Energy & Electrical Trades",
                "sub_category": "Off-Grid Solar PV & Battery Storage",
                "title": "Solar PV Installation, Inverter Sizing & Off-Grid Battery Maintenance (Tiers 1–3)",
                "tier_scope": "Tier 1 PV & DC Safety • Tier 2 Load & Hybrid Sizing • Tier 3 BMS & O&M",
                "summary": (
                    "Job-ready solar technician curriculum covering DC safety, series/parallel array wiring, "
                    "MPPT battery-first commissioning, appliance watt-hour sizing, hydraulic lug crimping, "
                    "LiFePO4/tubular battery maintenance, and quarterly O&M contracting."
                ),
                "target_audience": (
                    "Youth apprentices, electricians, rural mini-grid technicians, facility maintenance staff, "
                    "and renewable energy entrepreneurs."
                ),
                "is_low_data_friendly": True,
                "startup_tool_cost": "medium",
                "development_status": "pilot_ready",
                "linked_trade_course": tier1_course,
                "display_order": 7,
                "sponsorship_cta_label": "Sponsor 25-Technician Solar PV Training & Tool Bench ($8,400)",
            },
        )
        roadmap_obj, _ = RoadmapCourse.objects.update_or_create(
            slug="solar-pv-inverter-offgrid-battery-maintenance",
            defaults=roadmap_defaults,
        )

        slots = [
            (
                "Solar PV Practical Training Rack (4x 400W Panels, 60A MPPT, 3.5kVA Hybrid Inverter & 24V LiFePO4)",
                "hardware",
                "Complete live-commissionable training rig with DC/AC breakers, Type-2 SPDs, copper busbars, and earth rod.",
                "medium",
                "$4,900 (₦7,840,000)",
                1,
            ),
            (
                "Solar Technician Diagnostic & Crimping Toolkits (10 Sets)",
                "tool",
                "True-RMS AC/DC clamp meters, ratcheting MC4 crimpers, hydraulic lug crimpers, insulated screwdrivers, and safety harnesses.",
                "medium",
                "$2,300 (₦3,680,000)",
                2,
            ),
            (
                "50-Trainee Tier 2 & Tier 3 Solar Commissioning & QR Competency Vouchers",
                "software",
                "Covers Tier 2 sizing audits, Tier 3 fault-finding practicals, and QR-verifiable solar installer certificates.",
                "low",
                "$1,200 (₦1,920,000)",
                3,
            ),
        ]
        for eq_name, s_type, spec_txt, cost_t, price_disp, ord_num in slots:
            SponsoredEquipmentSlot.objects.update_or_create(
                roadmap_course=roadmap_obj,
                equipment_name=eq_name[:200],
                defaults=_filter_fields(
                    SponsoredEquipmentSlot,
                    {
                        "slot_type": s_type,
                        "technical_spec": spec_txt,
                        "cost_tier": cost_t,
                        "estimated_price_display": price_disp[:80],
                        "display_order": ord_num,
                    },
                ),
            )

        self.stdout.write(
            self.style.SUCCESS(
                "SUCCESS: Seeded Tier 1-3 Solar PV Installation, Inverter Sizing & Off-Grid Battery Maintenance track (3 tiers, 6 modules, 12 lessons, 7-language glossary, and RoadmapCourse)."
            )
        )
