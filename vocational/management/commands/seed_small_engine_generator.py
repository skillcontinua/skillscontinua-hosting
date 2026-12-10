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
    help = "Seeds the 3-Tier Small-Engine, Generator & Two-Wheeler Mechanical Maintenance Track."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="small-engine-generator-maintenance",
            defaults=_filter_fields(
                TradeCategory,
                {
                    "name": "Small-Engine, Generator & Two-Wheeler Mechanical Maintenance",
                    "description": (
                        "Practical mechanical and electrical maintenance track covering 4-stroke petrol/diesel generators, "
                        "water pumps, and commercial motorcycles: oil & air filtration, carburetor ultrasonic cleaning, "
                        "OHV valve lash adjustment, AVR & alternator testing, top-end piston/ring rebuilds, and shop safety."
                    ),
                    "icon_class": "bi-gear-wide-connected",
                },
            ),
        )

        tiers_spec = [
            {
                "slug": "small-engine-generator-t1",
                "title": "Tier 1: 4-Stroke Engine Fundamentals, Lubrication, Ignition & Fuel Servicing",
                "tier": "tier_1",
                "hours": 24,
                "description": (
                    "Execute factory-standard preventive maintenance on portable generators, irrigation pumps, and "
                    "commuter motorcycles: oil changes, dual-stage air filters, spark plug testing, and fuel system care."
                ),
                "safety": (
                    "Carbon Monoxide, Fire & Burn Safety: Operate engines strictly outdoors with exhaust pointed away "
                    "from buildings; extinguish all open flames and disconnect spark plug boot before fuel work; and "
                    "allow exhaust mufflers to cool before servicing."
                ),
                "tools": (
                    "Metric Combination Wrench & Socket Set (8mm–22mm), Spark Plug Socket (16mm/21mm), Feeler Gauge Set, "
                    "Oil Drain Pan & Funnel, Carburetor Cleaner Spray, Compressed Air / Brass Brush, Nitrile Gloves & Goggles"
                ),
                "field_tips": (
                    "Whenever a 4-stroke generator cranks normally with good spark and fuel yet refuses to start, check "
                    "the crankcase oil level and low-oil float sensor—low oil grounds the ignition coil automatically."
                ),
                "modules": [
                    (
                        "Module 1: Workshop Safety, 4-Stroke Cycle & Lubrication Systems",
                        [
                            (
                                "1.1 Carbon Monoxide Prevention, Fuel Fire Control & Spark Boot Isolation",
                                "Eliminate exhaust poisoning and petrol flash hazards in mechanical workshops and residential "
                                "generator installations.",
                                "1. Place generators >= 3 meters from doors/windows in open-air ventilated enclosures.\n"
                                "2. Pull spark plug high-tension cap and ground it before rotating flywheel by hand.\n"
                                "3. Keep an ABC dry-powder fire extinguisher within arm's reach of fuel benches.\n"
                                "Trap: Testing spark plugs over an open spark-plug hole filled with atomized fuel vapor.",
                            ),
                            (
                                "1.2 Crankcase Oil Viscosity, Warm Draining & Low-Oil Sensor Diagnostics",
                                "Select SAE 10W-30 / 20W-50 engine oils, drain contaminated oil while warm, and test "
                                "magnetic low-oil shutdown switches.",
                                "1. Run engine 3 minutes to suspend sludge, shut off, and drain oil into catch pan.\n"
                                "2. Refill to top thread of dipstick without overfilling (overfill causes blue exhaust smoke).\n"
                                "3. Test low-oil sensor continuity with multimeter when crankcase is empty vs. full.\n"
                                "Trap: Forgetting to refill oil after draining, seizing the connecting rod in 60 seconds.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Air Filtration, Ignition Spark & Carburetor Bowl Servicing",
                        [
                            (
                                "2.1 Dual-Stage Air Filter Cleaning & Spark Plug Gap / Ignition Coil Setup",
                                "Service foam/paper air elements to prevent abrasive dust scoring cylinders, and gap "
                                "spark plugs and magneto coils accurately.",
                                "1. Wash foam pre-filter in mild detergent, dry completely, and coat lightly with clean engine oil.\n"
                                "2. Set spark plug electrode gap to 0.70mm–0.80mm using a wire feeler gauge.\n"
                                "3. Set ignition coil-to-flywheel magnet air gap to 0.30mm–0.40mm.\n"
                                "Trap: Blowing compressed air through paper air filters from the outside in, driving dust deeper.",
                            ),
                            (
                                "2.2 Fuel Sediment Bowl, Float Needle Valve & Main/Pilot Jet Cleaning",
                                "Clear stale fuel varnish from carburetor bowls, brass emulsion tubes, and pilot jets "
                                "without enlarging precision fuel orifices.",
                                "1. Shut fuel petcock, remove bowl bolt, and inspect float needle tip for rubber wear.\n"
                                "2. Unscrew main jet and emulsion tube; clean orifices with carb spray and soft copper strand.\n"
                                "3. Reassemble with intact bowl O-ring and check for zero fuel weeping.\n"
                                "Trap: Poking steel drill bits or sewing needles through brass jets, ruining air-fuel ratio.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "A 4-stroke petrol generator has clean fuel and a new spark plug, but has zero spark until the yellow low-oil sensor wire is unplugged. What is the cause?",
                        "Low crankcase oil level or a stuck low-oil float switch grounding the ignition coil",
                        "A flat rear motorcycle tire",
                        "Excessive alternator voltage",
                        "An over-tightened air filter wing nut",
                        "A",
                        "The low-oil protection module grounds the magneto kill circuit to prevent engine seizure when oil is low.",
                    ),
                    (
                        "Why must technicians never use hard steel wire or drill bits to clean brass carburetor jets?",
                        "Steel enlarges the precision-drilled brass orifice, causing an overly rich fuel mixture, black smoke, and high fuel consumption",
                        "Brass jets are magnetic and stick to steel",
                        "Steel turns petrol into diesel",
                        "Carburetor jets do not have holes",
                        "A",
                        "Even a 0.05mm enlargement of a jet orifice ruins fuel metering; use solvent spray and soft copper strands.",
                    ),
                ],
            },
            {
                "slug": "small-engine-generator-t2",
                "title": "Tier 2: OHV Valve Lash, Governor Tuning, Alternator AVR & Motorcycle Servicing",
                "tier": "tier_2",
                "hours": 28,
                "description": (
                    "Diagnose hard starting, RPM hunting, and zero-voltage generator outputs: adjust OHV intake/exhaust "
                    "valve clearances, calibrate mechanical governors, test AVR/carbon brushes, and service two-wheelers."
                ),
                "safety": (
                    "Live Alternator AC & Rotating Flywheel Safety: Keep hands, loose clothing, and meter leads clear of "
                    "spinning cooling fans; isolate generator main AC breaker before probing AVR terminals; and block "
                    "motorcycle wheels securely on a center stand."
                ),
                "tools": (
                    "Precision Feeler Gauge Set (0.05mm–1.00mm), Compression Tester Gauge, Digital Tachometer / Hz Meter, "
                    "True-RMS Multimeter, Torque Wrench, Chain Breaker & Rivet Tool"
                ),
                "field_tips": (
                    "In a 50Hz generator, engine RPM directly controls AC frequency (3,000 RPM = 50 Hz)—always adjust the "
                    "governor speed screw to 51.5–52.0 Hz at no-load BEFORE tweaking the AVR voltage potentiometer."
                ),
                "modules": [
                    (
                        "Module 1: Compression Testing, OHV Valve Lash & Governor Synchronization",
                        [
                            (
                                "1.1 Cylinder Compression Testing & Cold TDC OHV Valve Adjustment",
                                "Measure cranking PSI and adjust intake (0.15mm) and exhaust (0.20mm) rocker clearances "
                                "at Top Dead Center on the compression stroke.",
                                "1. Rotate flywheel clockwise until piston reaches Top Dead Center (both valves closed).\n"
                                "2. Slide 0.15mm feeler gauge under intake rocker and 0.20mm under exhaust rocker.\n"
                                "3. Tighten locknut while holding adjuster stud and re-verify slight drag.\n"
                                "Trap: Setting valve lash on the exhaust overlap stroke instead of compression TDC.",
                            ),
                            (
                                "1.2 Mechanical Governor Arm Calibration & Eliminating Engine Hunting/Surging",
                                "Synchronize the governor shaft with the carburetor throttle lever and cure rhythmic RPM "
                                "surging caused by lean pilot circuits or stretched governor springs.",
                                "1. Loosen governor arm pinch bolt, hold throttle wide open, and rotate governor shaft full direction.\n"
                                "2. Torque pinch bolt and verify smooth return spring tension.\n"
                                "3. Clean tiny black plastic idle jet under the idle speed screw if engine hunts at no-load.\n"
                                "Trap: Bending governor linkage rods with pliers instead of resetting shaft synchronization.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Generator AVR, Carbon Brushes & Two-Wheeler Drive/Charging Systems",
                        [
                            (
                                "2.1 Alternator Excitation, Carbon Brushes, Slip Rings & AVR Replacement",
                                "Troubleshoot generators that run smoothly yet output 0V–40V AC by inspecting carbon "
                                "brushes, rotor slip rings, and the Automatic Voltage Regulator (AVR).",
                                "1. Inspect carbon brushes for wear (<6mm remaining) or sticking in holder.\n"
                                "2. Measure rotor resistance across slip rings (typically 35–65 Ohms depending on kVA).\n"
                                "3. Verify 51.5 Hz no-load frequency, then trim AVR screw to 225V–230V AC.\n"
                                "Trap: Cranking AVR voltage up to compensate for a slow-running engine below 47 Hz.",
                            ),
                            (
                                "2.2 Two-Wheeler Chain/Sprocket Drive, Drum/Disc Brakes & 12V Rectifier Testing",
                                "Adjust drive chain slack (20–30mm), service brake shoes/pads, and test motorcycle stator "
                                "AC output and regulator/rectifier DC charging voltage.",
                                "1. Set rear chain slack to 20–30mm at tightest spot and align axle marks equally.\n"
                                "2. Measure battery voltage at 3,000 RPM (healthy charging reads 13.8V–14.5V DC).\n"
                                "3. Check stator yellow phase wires for AC output and zero short to engine ground.\n"
                                "Trap: Overtightening a motorcycle drive chain, snapping the countershaft bearing or chain.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "At what engine speed must a 2-pole 50Hz AC generator run to produce 50 Hz electricity?",
                        "3,000 RPM (50 revolutions per second)",
                        "1,200 RPM",
                        "6,500 RPM",
                        "750 RPM",
                        "A",
                        "Frequency (Hz) = (RPM × Poles) / 120; for a 2-pole alternator, 3,000 × 2 / 120 = 50 Hz.",
                    ),
                    (
                        "What are the standard cold OHV valve clearances for most 4-stroke small engines (168F/GX160/GX200)?",
                        "Intake: 0.15 mm | Exhaust: 0.20 mm",
                        "Intake: 1.50 mm | Exhaust: 2.00 mm",
                        "Intake: 0.00 mm | Exhaust: 0.00 mm",
                        "Intake: 0.80 mm | Exhaust: 0.90 mm",
                        "A",
                        "0.15mm intake and 0.20mm exhaust (slightly larger on exhaust for thermal expansion) maintain full valve sealing.",
                    ),
                ],
            },
            {
                "slug": "small-engine-generator-t3",
                "title": "Tier 3: Top-End Engine Overhaul, Stator Winding Diagnostics & Service Shop Ops",
                "tier": "tier_3",
                "hours": 26,
                "description": (
                    "Perform complete top-end engine rebuilds (piston rings, cylinder honing, valve lapping), diagnose "
                    "burnt alternator windings, and run a profitable small-engine and fleet repair shop."
                ),
                "safety": (
                    "Heavy Lifting, Flywheel Puller & Gasket Solvent Safety: Always use a dedicated jaw/bolt flywheel "
                    "puller (never hammer the crankshaft snout); wear eye protection when compressing piston rings; and "
                    "dispose of waste engine oil in sealed recycling drums."
                ),
                "tools": (
                    "Piston Ring Compressor, Valve Lapping Stick & Grinding Paste, Cylinder Bore Gauge / Micrometer, "
                    "Flywheel Puller, Torque Wrench (10–60 Nm), Insulation Resistance / Continuity Tester"
                ),
                "field_tips": (
                    "Stagger piston ring end-gaps 120 degrees apart and keep end-gaps away from the piston thrust faces—"
                    "aligned ring gaps cause severe blow-by and oil burning immediately after a rebuild."
                ),
                "modules": [
                    (
                        "Module 1: Top-End Piston Ring Replacement, Valve Lapping & Head Torquing",
                        [
                            (
                                "1.1 Cylinder Glaze Breaking, Piston Ring Orientation & 120° Gap Staggering",
                                "Inspect cylinder walls for scoring, verify ring end-gap inside the bore, and install "
                                "compression and oil-control rings in exact top-mark orientation.",
                                "1. Check ring end-gap in cylinder bore with feeler gauge (0.20mm–0.40mm).\n"
                                "2. Install rings with manufacturer top marks ('N' or 'T') facing the piston crown.\n"
                                "3. Stagger top, second, and oil ring gaps 120° apart and oil skirt before insertion.\n"
                                "Trap: Installing the second scraper ring upside down, pumping oil into the combustion chamber.",
                            ),
                            (
                                "1.2 Intake/Exhaust Valve Lapping & Cross-Pattern Cylinder Head Torquing",
                                "Lap pitted valve seats to a uniform matte grey ring, test seal with petrol, and torque "
                                "cylinder head bolts in a progressive cross sequence.",
                                "1. Apply fine grinding paste to valve face and spin suction lapping stick back-and-forth.\n"
                                "2. Clean all paste thoroughly and verify zero leakage with solvent in ports.\n"
                                "3. Torque cylinder head bolts in 2 stages (12 Nm -> 24 Nm) in an X-pattern.\n"
                                "Trap: Leaving abrasive valve grinding paste inside intake ports, destroying new rings.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Alternator Winding Resistance Audits & Fleet Service Business",
                        [
                            (
                                "2.1 Stator Main, Excitation & DC 12V Winding Continuity / Insulation Checks",
                                "Use a multimeter to separate a failed AVR from burnt copper stator windings before "
                                "quoting an alternator rewind.",
                                "1. Disconnect AVR plug and measure main AC winding ohms (typically 0.4–1.8 Ohms).\n"
                                "2. Measure excitation winding ohms (typically 1.5–4.0 Ohms) and check zero continuity to stator iron.\n"
                                "3. Inspect copper varnish for dark burnt odor or melted insulation.\n"
                                "Trap: Buying a new AVR when the stator excitation winding is shorted to ground.",
                            ),
                            (
                                "2.2 Flat-Rate Service Packages, Parts Authenticity & Commercial Fleet Retainers",
                                "Package 50-hour generator and motorcycle maintenance plans for clinics, telecom towers, "
                                "barbershops, and delivery riders.",
                                "1. Offer fixed-price '50-Hour Express Tune-Up' kits (oil, plug, air filter, carb clean, valve check).\n"
                                "2. Record engine serial numbers, run-hour readings, and replaced parts on service tags.\n"
                                "3. Stock genuine gaskets, AVRs, carbon brushes, and carburetor repair kits.\n"
                                "Trap: Reusing crushed metal cylinder head gaskets, causing immediate compression leaks.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "How should piston ring end-gaps be positioned around the piston before sliding it into the cylinder?",
                        "Staggered 120 degrees apart with ring top markings facing upward toward the piston crown",
                        "All aligned in a single straight vertical line",
                        "Placed inside the wrist-pin bore",
                        "Hammered shut with zero gap",
                        "A",
                        "Staggering ring gaps 120° apart prevents combustion blow-by and oil migration past the piston.",
                    ),
                    (
                        "What does continuity (low ohms) between a generator's stator winding wire and the bare steel frame indicate?",
                        "A shorted stator winding to ground—the stator requires repair or rewinding",
                        "A normal healthy alternator",
                        "A full fuel tank",
                        "A properly adjusted valve lash",
                        "A",
                        "Stator copper windings must be completely insulated from the steel laminations; ground continuity means insulation failure.",
                    ),
                ],
            },
        ]

        lesson_media = {
            ("tier_1", "1.1"): ("vocational/diagrams/small_engine/t1_preventive_service.svg", "Figure 1.1: 4-Stroke Engine & Generator Safety Controls", ""),
            ("tier_1", "1.2"): ("vocational/diagrams/small_engine/t1_preventive_service.svg", "Figure 1.2: Crankcase Lubrication & Low-Oil Sensor Circuit", ""),
            ("tier_1", "2.1"): ("vocational/diagrams/small_engine/t1_preventive_service.svg", "Figure 2.1: Dual-Stage Air Filtration & Ignition Spark Gap", ""),
            ("tier_1", "2.2"): ("vocational/diagrams/small_engine/t1_preventive_service.svg", "Figure 2.2: Carburetor Bowl, Float Valve & Brass Jet Care", ""),
            ("tier_2", "1.1"): ("vocational/diagrams/small_engine/t2_valves_carb_avr.svg", "Figure T2-1.1: Cold TDC OHV Valve Lash Adjustment (0.15/0.20mm)", ""),
            ("tier_2", "1.2"): ("vocational/diagrams/small_engine/t2_valves_carb_avr.svg", "Figure T2-1.2: Mechanical Governor & Anti-Hunting Calibration", ""),
            ("tier_2", "2.1"): ("vocational/diagrams/small_engine/t2_valves_carb_avr.svg", "Figure T2-2.1: 50Hz Generator Frequency & AVR Voltage Setup", ""),
            ("tier_2", "2.2"): ("vocational/diagrams/small_engine/t2_valves_carb_avr.svg", "Figure T2-2.2: Two-Wheeler Chain Slack & 12V Charging Audit", ""),
            ("tier_3", "1.1"): ("vocational/diagrams/small_engine/t3_overhaul_alternator.svg", "Figure T3-1.1: Piston Ring 120° Stagger & Cylinder Honing", ""),
            ("tier_3", "1.2"): ("vocational/diagrams/small_engine/t3_overhaul_alternator.svg", "Figure T3-1.2: Valve Seat Lapping & Cross-Pattern Head Torque", ""),
            ("tier_3", "2.1"): ("vocational/diagrams/small_engine/t3_overhaul_alternator.svg", "Figure T3-2.1: Stator Winding Resistance & Ground Fault Testing", ""),
            ("tier_3", "2.2"): ("vocational/diagrams/small_engine/t3_overhaul_alternator.svg", "Figure T3-2.2: 50-Hour Fleet Tune-Up & Workshop Economics", ""),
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
                            "summary": f"Applied small-engine, generator, and two-wheeler mechanical module for {course.title}.",
                        },
                    ),
                )
                for l_order, (l_title, l_obj, l_steps) in enumerate(lessons, start=1):
                    code_prefix = l_title.split(" ", 1)[0]
                    v_path, v_cap, v_url = lesson_media.get(
                        (spec["tier"], code_prefix),
                        ("vocational/diagrams/small_engine/t1_preventive_service.svg", f"Visual Guide: {l_title}", ""),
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
                                    f"Inspect the mechanical schematic below and diagnose engine/generator faults in the Small-Engine Tune-Up Lab."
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
                "OHV Valve Lash (Clearance)",
                "Precise gap measured with a feeler gauge between the rocker arm and valve stem at cold TDC (typically 0.15mm intake, 0.20mm exhaust).",
                {
                    "fr": ("Jeu aux soupapes OHV", "Écart précis mesuré à froid au PMH entre culbuteur et soupape (0,15 mm admission, 0,20 mm échappement)."),
                    "es": ("Holgura de válvulas OHV", "Separación medida en frío en PMS entre balancín y válvula (0,15 mm admisión, 0,20 mm escape)."),
                    "de": ("OHV-Ventilspiel", "Kalt gemessenes Spiel zwischen Kipphebel und Ventilschaft im OT (0,15 mm Einlass, 0,20 mm Auslass)."),
                    "ha": ("Tazarar Bawul (OHV Valve Lash)", "Ƙaramin gibi da ake aunawa da feeler gauge tsakanin rocker arm da valve (0.15mm intake, 0.20mm exhaust)."),
                    "ig": ("Oghere Valve (OHV Valve Lash)", "Obere oghere a na-atụ n'etiti rocker arm na valve mgbe injin jụrụ oyi (0.15mm na 0.20mm)."),
                    "yo": ("Àlàfo Fáàfù (OHV Valve Lash)", "Àlàfo tí a fi feeler gauge wọ̀n láàárín rocker arm àti fáàfù nígbà tí ẹ́ńjìnnì bá tutù."),
                },
            ),
            (
                "Automatic Voltage Regulator (AVR)",
                "Electronic generator module that regulates rotor field excitation current to hold AC output steady at 220V–230V under changing loads.",
                {
                    "fr": ("Régulateur automatique de tension (AVR)", "Module électronique stabilisant la tension de sortie du générateur à 220–230 V AC."),
                    "es": ("Regulador automático de voltaje (AVR)", "Módulo electrónico que mantiene estable el voltaje de salida del generador en 220–230 V."),
                    "de": ("Automatischer Spannungsregler (AVR)", "Elektronikmodul im Generator zur Stabilisierung der Ausgangsspannung auf 220–230 V."),
                    "ha": ("Na'urar Daidaita Wutar Janareta (AVR)", "Na'urar da ke daidaita ƙarfin wutar janareta a 220V–230V ko da an ƙara kaya."),
                    "ig": ("Nchịkwa Ọkụ Jenaretọ (AVR)", "Ngwaọrụ na-eme ka ọkụ jenaretọ kwụsie ike na 220V–230V."),
                    "yo": ("Olùdarí Fóltéèjì Jẹ́nẹ́rétọ̀ (AVR)", "Ẹ̀rọ tí ń mú kí iná jẹ́nẹ́rétọ̀ dúró ní 220V–230V láì jókòó tàbí ga jù."),
                },
            ),
            (
                "Low-Oil Shutdown Float Switch",
                "Crankcase sensor that grounds the ignition coil when engine oil drops below safe operating level, preventing piston and rod seizure.",
                {
                    "fr": ("Capteur de niveau d'huile bas", "Interrupteur à flotteur coupant l'allumage si le niveau d'huile est insuffisant."),
                    "es": ("Sensor de bajo nivel de aceite", "Interruptor que apaga el encendido si el aceite del cárter baja del nivel seguro."),
                    "de": ("Ölmangelschalter", "Schwimmerschalter im Kurbelgehäuse, der bei Ölmangel die Zündung unterbricht."),
                    "ha": ("Na'urar Kashe Injin Idan Mai Ya Ƙare", "Na'urar cikin injin da ke kashe wutar spark idan man injin ya yi ƙasa don kare lalacewa."),
                    "ig": ("Ngwa Nchedo Mmanụ Injin", "Ngwaọrụ na-agbanyụ ọkụ spark ma ọ bụrụ na mmanụ injin ebelata nke ukwuu."),
                    "yo": ("Ẹ̀rọ Ìdádúró Nítorí Àìtó Epo", "Ẹ̀rọ inú ẹ́ńjìnnì tí ń pa iná spark tí epo bá dín kù láti dènà kí ẹ́ńjìnnì má baà jóná."),
                },
            ),
            (
                "Top Dead Center (TDC)",
                "Highest point of piston travel inside the cylinder; compression TDC is the exact reference point for setting OHV valve clearances.",
                {
                    "fr": ("Point mort haut (PMH)", "Position la plus haute du piston dans le cylindre, référence pour le réglage des soupapes."),
                    "es": ("Punto muerto superior (PMS)", "Punto más alto del recorrido del pistón; referencia en compresión para calibrar válvulas."),
                    "de": ("Oberer Totpunkt (OT)", "Höchster Punkt des Kolbens im Zylinder; Bezugspunkt zum Einstellen des Ventilspiels."),
                    "ha": ("Kololuwar Piston (TDC)", "Mafi girman matsayin piston a cikin silinda inda ake saita tazarar valve."),
                    "ig": ("Isi Ebe Piston (TDC)", "Ebe kachasị elu piston na-eru n'ime cylinder ebe a na-edozi valve."),
                    "yo": ("Òkè Pátápátá Piston (TDC)", "Ibùdó tó ga jù lọ tí piston ń dé nínú cylinder láti ṣètò àlàfo fáàfù."),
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
                        "glossary_category": "tools",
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
                "category": "Mechanical & Power Systems Trades",
                "sub_category": "Small-Engine, Generator & Two-Wheeler Repair",
                "title": "Small-Engine, Generator & Two-Wheeler Mechanical Maintenance (Tiers 1–3)",
                "tier_scope": "Tier 1 Preventive Service • Tier 2 Valves, Carb & AVR • Tier 3 Overhaul & Stators",
                "summary": (
                    "High-employment mechanical maintenance pathway covering 4-stroke petrol/diesel generators, water "
                    "pumps, and motorcycles: lubrication, carburetor jetting, cold TDC OHV valve adjustment, 50Hz/AVR "
                    "calibration, piston ring top-end rebuilds, and fleet maintenance contracts."
                ),
                "target_audience": (
                    "Youth apprentices, roadside mechanics, motorcycle fleet technicians, facility maintenance staff, "
                    "and generator service entrepreneurs."
                ),
                "is_low_data_friendly": True,
                "startup_tool_cost": "low",
                "development_status": "pilot_ready",
                "linked_trade_course": tier1_course,
                "display_order": 9,
                "sponsorship_cta_label": "Sponsor 25-Mechanic Small-Engine & Generator Training Bay ($6,800)",
            },
        )
        roadmap_obj, _ = RoadmapCourse.objects.update_or_create(
            slug="small-engine-generator-two-wheeler-maintenance",
            defaults=roadmap_defaults,
        )

        slots = [
            (
                "4-Stroke Generator & Two-Wheeler Cutaway Training Engines (6 Units)",
                "hardware",
                "168F/GX200 OHV engines, 3.5kVA AVR alternator units, and 125cc motorcycle engines mounted on steel bench frames.",
                "medium",
                "$3,900 (₦6,240,000)",
                1,
            ),
            (
                "Precision Mechanic Toolboxes, Feeler Gauges, Compression Testers & Tachometers (15 Sets)",
                "tool",
                "Metric socket/wrench kits, feeler gauges, compression testers, digital tachometers, torque wrenches, and valve lapping tools.",
                "low",
                "$1,950 (₦3,120,000)",
                2,
            ),
            (
                "100-Trainee Rebuild Gasket/Ring Consumables & QR Mechanic Credential Vouchers",
                "software",
                "Piston ring sets, head gaskets, carb repair kits, AVR modules, and QR-verifiable mechanical certificates.",
                "low",
                "$950 (₦1,520,000)",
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
                "SUCCESS: Seeded Tier 1-3 Small-Engine, Generator & Two-Wheeler Mechanical Maintenance track (3 tiers, 6 modules, 12 lessons, 7-language glossary, and RoadmapCourse)."
            )
        )
