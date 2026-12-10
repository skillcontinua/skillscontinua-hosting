from django.core.management.base import BaseCommand
from django.db import transaction

from assessments.models import Question, Quiz
from partnerships.models import RoadmapCourse
from vocational.models import (
    TradeCategory,
    TradeCourse,
    TradeGlossaryTerm,
    TradeLesson,
    TradeModule,
)


class Command(BaseCommand):
    help = "Seed Heavy Earth-Moving Equipment 12-module curriculum across Tiers 1-3 and 4 role pathways."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="heavy-earth-moving-plant",
            defaults={
                "name": "Heavy Earth-Moving Equipment Operations, Hydraulics & Fleet Maintenance",
                "name_fr": "Engins lourds de terrassement : conduite, hydraulique et maintenance",
                "name_es": "Maquinaria pesada de movimiento de tierras: operación, hidráulica y mantenimiento",
                "name_pt": "Equipamentos pesados de terraplenagem: operação, hidráulica e manutenção",
                "name_sw": "Mitambo Mizito ya Kuchimba Udongo: Uendeshaji, Hidroliki na Matengenezo",
                "name_ar": "معدات تحريك التربة الثقيلة: التشغيل والهيدروليكا وصيانة الأساطيل",
                "name_ig": "Igwe Mbugharị Ala Dị Arọ: Ịrụ Ọrụ, Hydraulics na Ndozi",
                "description": "12-module heavy earth-moving programme modelled on NCCER, Skilled Trades Ontario, and Australian MEM hydraulic standards across Operator, Repair Technician, Maintenance Technician, and Safety Crew pathways.",
                "logo_svg_or_icon": "bi-truck-flatbed",
            },
        )

        tiers_spec = [
            {
                "slug": "heavy-earth-moving-foundation-t1",
                "tier": "tier_1",
                "is_free_tier": True,
                "level": "Foundation",
                "duration_hours": 144,
                "title": "Heavy Earth-Moving Stage 1 (Tier 1 Free): Site Safety, Anatomy & Pre-Start Checks (Modules 1–3)",
                "title_fr": "Terrassement lourd Niveau 1 (Gratuit) : Sécurité chantier, anatomie et contrôles avant démarrage (Modules 1–3)",
                "title_es": "Movimiento de tierras Nivel 1 (Gratis): Seguridad en obra, anatomía e inspecciones previas (Módulos 1–3)",
                "title_pt": "Terraplenagem Nível 1 (Gratuito): Segurança de obra, anatomia e inspeções diárias (Módulos 1–3)",
                "title_sw": "Mitambo Mizito Ngazi ya 1 (Bure): Usalama wa Eneo, Sehemu za Mitambo na Ukaguzi (Moduli 1–3)",
                "title_ar": "معدات تحريك التربة المستوى 1 (مجاني): سلامة الموقع وتشريح المعدات والفحص اليومي (الوحدات 1–3)",
                "title_ig": "Igwe Mbugharị Ala Nzọụkwụ 1 (Efu): Nchekwa Ebe Ọrụ, Akụkụ Igwe na Nnyocha Kwa Ụbọchị (Modulu 1–3)",
                "description": "Free Tier 1 foundation covering Modules 1–3 (3 x 48h units): site hazards, overhead power-line approach limits, machine anatomy/decals, and walk-around pre-start & post-operation checks.",
                "credential_awarded": "Tier 1 Readiness Record — Heavy Plant Site Safety & Pre-Start Inspection",
                "required_tools": "High-Vis Class 3 Vest, Hard Hat, Steel-Toe Boots, Hearing Protection, Tyre Tread & Track Pitch Gauge, Walk-Around Defect Logbook, LOTO Padlock.",
                "safety_guidelines": "MANDATORY APPROACH LIMITS: Maintain >= 3.0m clearance from overhead lines up to 50kV, keep tracks >= 1.5x trench depth from edges, and halt immediately if spotter eye contact is lost.",
                "field_tips_summary": "Follow Ontario's practical standard: complete a structured 360-degree ground walk-around before mounting, warm up hydraulics at low idle, and log every defect before signing off.",
                "course_glossary_overview": "Covers ROPS/FOPS, Safe Limits of Approach, Swing Radius Barricade, Undercarriage Pitch, and Daily Defect Logbook.",
                "svg": "vocational/diagrams/heavy_earth_moving_site_safety.svg",
                "modules": [
                    (1, "Module 1 (48h): Site Safety, Overhead Approach Limits & Hazard Awareness", "Fire safety, PPE, ground/slope stability, overhead power lines, underground utilities, hand signals, spotters, and rollover rescue."),
                    (2, "Module 2 (48h): Machine Anatomy, Decals & 7-Language Terminology", "Dozers, excavators, wheel loaders, motor graders, compactors, and articulated dump trucks; reading OEM manuals and warning decals."),
                    (3, "Module 3 (48h): Pre-Start Walk-Around Inspection, Warm-Up & Post-Operation Procedures", "360-degree walk-around checklist, fluid compartments, tracks/tyres, warm-up/cool-down sequence, and defect reporting."),
                ],
            },
            {
                "slug": "heavy-earth-moving-operator-skills-t2",
                "tier": "tier_2",
                "is_free_tier": False,
                "level": "Intermediate",
                "duration_hours": 192,
                "title": "Heavy Earth-Moving Stage 2 (Tier 2): Excavator, Dozer, Loader & Compaction Operations (Modules 4–7)",
                "title_fr": "Terrassement lourd Niveau 2 : Conduite pelles, bouteurs, chargeuses et compacteurs (Modules 4–7)",
                "title_es": "Movimiento de tierras Nivel 2: Operación de excavadoras, bulldozers, cargadoras y compactadores (Módulos 4–7)",
                "title_pt": "Terraplenagem Nível 2: Operação de escavadeiras, tratores de esteira, carregadeiras e rolos (Módulos 4–7)",
                "title_sw": "Mitambo Mizito Ngazi ya 2: Uendeshaji wa Excavator, Dozer, Loader na Roller (Moduli 4–7)",
                "title_ar": "معدات تحريك التربة المستوى 2: تشغيل الحفارات والجرافات واللوادر والمداحل (الوحدات 4–7)",
                "title_ig": "Igwe Mbugharị Ala Nzọụkwụ 2: Ịrụ Ọrụ Excavator, Dozer, Loader na Roller (Modulu 4–7)",
                "description": "Stage 2 yard and simulator training covering Modules 4–7 (4 x 48h units): excavators, dozers & motor graders, loaders/backhoes/haul trucks, and compaction & site levelling.",
                "credential_awarded": "Tier 2 Operator Competency Certificate — Heavy Earth-Moving Equipment",
                "required_tools": "Pre-Yard Simulator Console, Grade Laser Receiver, Two-Way Spotter Radio, Wheel Chocks, Yard Cone & Swing-Radius Barricade Kit.",
                "safety_guidelines": "Never swing a loaded bucket over a haul-truck cab. Travel with loader buckets low to the ground and move straight up or down steep grades—never diagonally.",
                "field_tips_summary": "Position haul trucks at a 30–45 degree angle to the excavator bench to minimize swing arc and boost cycle productivity.",
                "course_glossary_overview": "Covers Trench Benching, Blade Pitch/Tilt, Articulated Dump Truck (ADT) Center-Pin Safety, and Proctor Compaction Passes.",
                "svg": "vocational/diagrams/heavy_earth_moving_site_safety.svg",
                "modules": [
                    (4, "Module 4 (48h): Excavator Operations — Trenching, Truck Loading & Swing Safety", "ISO/SAE control patterns, trenching, attachments, slope stability, and swing-radius exclusion."),
                    (5, "Module 5 (48h): Dozers & Motor Graders — Pushing, Ripping & Grade Control", "Slot dozing, ripping hardpan, moldboard angle/pitch, and cross-slope finishing."),
                    (6, "Module 6 (48h): Wheel Loaders, Backhoes & Articulated Haul Trucks", "V-pattern stockpile loading, load-carry stability, and rigid/articulated dump truck haulage."),
                    (7, "Module 7 (48h): Compaction Rollers & Site Levelling Works", "Smooth-drum, padfoot, and pneumatic rollers, compaction patterns, and laser grade checks."),
                ],
            },
            {
                "slug": "heavy-earth-moving-hydraulics-mastery-t3",
                "tier": "tier_3",
                "is_free_tier": False,
                "level": "Advanced",
                "duration_hours": 240,
                "title": "Heavy Earth-Moving Stages 3–4 (Tier 3): Mobile Hydraulics, Diesel, Fleet PM & Capstone (Modules 8–12)",
                "title_fr": "Terrassement lourd Niveau 3 : Hydraulique mobile, moteurs diesel, maintenance et examen final (Modules 8–12)",
                "title_es": "Movimiento de tierras Nivel 3: Hidráulica móvil, diésel, mantenimiento de flotas y evaluación final (Módulos 8–12)",
                "title_pt": "Terraplenagem Nível 3: Hidráulica móvel, diesel, manutenção de frotas e avaliação final (Módulos 8–12)",
                "title_sw": "Mitambo Mizito Ngazi ya 3: Hidroliki, Injini za Dizeli, Matengenezo na Mtihani Mkuu (Moduli 8–12)",
                "title_ar": "معدات تحريك التربة المستوى 3: الهيدروليكا المتنقلة والديزل وصيانة الأساطيل والتخرج (الوحدات 8–12)",
                "title_ig": "Igwe Mbugharị Ala Nzọụkwụ 3: Hydraulics, Injin Diesel, Ndozi Ụgbọ na Ule Ikpeazụ (Modulu 8–12)",
                "description": "Stages 3–4 covering Modules 8–12 (5 x 48h units): mobile hydraulics fault-finding (Australian MEM27017 standard), diesel/cooling diagnostics, electro-hydraulics & undercarriage wear, scheduled fleet PM, and QR-verified Role Pathway Capstone.",
                "credential_awarded": "Tier 3 Master Credential — Heavy Plant Technician / Master Operator / Safety Supervisor (SC-CERT)",
                "required_tools": "600-Bar Hydraulic Pressure Test Gauge Kit, Flow Meter, Infrared Thermometer, Diagnostic Scanner (CAN/J1939), Ultrasonic Undercarriage Wear Gauge, Oil Sampling Kit.",
                "safety_guidelines": "STORED HYDRAULIC ENERGY GATE: Lower all attachments to the ground, shut off engine, cycle pilot levers with key ON to bleed accumulators, and verify 0 bar before opening any hydraulic fitting. Never check for pinhole leaks with hands.",
                "field_tips_summary": "Over 75% of mobile hydraulic failures trace back to particle or water contamination—always cap open ports immediately and sample oil at every 250-hour interval.",
                "course_glossary_overview": "Covers Load-Sensing Piston Pumps, Case-Drain Flow, Pinhole Fluid Injection, J1939 Electro-Hydraulics, and Role Pathway Capstones.",
                "svg": "vocational/diagrams/mobile_hydraulics_diagnostics.svg",
                "modules": [
                    (8, "Module 8 (48h): Mobile Hydraulics — Pumps, Valves, Pressure Testing & Stored Energy", "Gear/vane/piston pumps, directional/relief valves, contamination control, and MEM27017 fault-finding."),
                    (9, "Module 9 (48h): Heavy Diesel Engine, Common-Rail Fuel & Cooling Systems", "Charge-air coolers, fuel water separators, overheating root-cause isolation, and exhaust aftertreatment."),
                    (10, "Module 10 (48h): Electro-Hydraulics, J1939 Sensors & Undercarriage Wear", "Proportional solenoid testing, CAN diagnostics, and measuring track link/roller/sprocket wear."),
                    (11, "Module 11 (48h): Scheduled Fleet Preventive Maintenance & Oil Sampling", "250/500/1000/2000-hour PM intervals, lubrication charts, SOS oil analysis, and downtime cost control."),
                    (12, "Module 12 (48h): Role Pathway Capstone & QR Credential Assessment", "Practical site exam & portfolio across Operator, Hydraulic/Repair Technician, Maintenance Tech, or Safety Crew."),
                ],
            },
        ]

        created_courses = {}
        for spec in tiers_spec:
            course, _ = TradeCourse.objects.update_or_create(
                slug=spec["slug"],
                defaults={
                    "category": cat,
                    "title": spec["title"],
                    "title_fr": spec["title_fr"],
                    "title_es": spec["title_es"],
                    "title_pt": spec["title_pt"],
                    "title_sw": spec["title_sw"],
                    "title_ar": spec["title_ar"],
                    "title_ig": spec["title_ig"],
                    "description": spec["description"],
                    "tier": spec["tier"],
                    "is_free_tier": spec["is_free_tier"],
                    "level": spec["level"],
                    "duration_hours": spec["duration_hours"],
                    "credential_awarded": spec["credential_awarded"],
                    "required_tools": spec["required_tools"],
                    "safety_guidelines": spec["safety_guidelines"],
                    "field_tips_summary": spec["field_tips_summary"],
                    "course_glossary_overview": spec["course_glossary_overview"],
                    "is_featured": spec["tier"] == "tier_1",
                },
            )
            created_courses[spec["tier"]] = course

            for mod_order, mod_title, mod_summary in spec["modules"]:
                mod, _ = TradeModule.objects.update_or_create(
                    trade_course=course,
                    order=mod_order,
                    defaults={
                        "title": mod_title,
                        "tier": spec["tier"],
                        "summary": mod_summary,
                    },
                )
                lesson, _ = TradeLesson.objects.update_or_create(
                    module=mod,
                    order=1,
                    defaults={
                        "title": f"{mod_title} — Field Standard & Checklists",
                        "is_free_preview": spec["is_free_tier"] and mod_order == 1,
                        "estimated_minutes": 45,
                        "learning_objectives": f"1. Execute {mod_title} to NCCER, Ontario, and Australian MEM safety standards.\n2. Complete structured walk-around and diagnostic logs.\n3. Qualify for the 4 Role Pathways (Operator, Repair Tech, Maintenance Tech, Safety Crew).",
                        "why_it_matters": "Heavy earth-moving equipment represents high capital value and extreme stored mechanical/hydraulic energy; disciplined inspections and fault isolation prevent fatal site accidents and costly fleet downtime.",
                        "core_explanation": "Each module is structured as a 48-hour unit combining pre-yard simulator rehearsal, 60-second visual procedure reels, and supervised partner-site practical execution.",
                        "step_by_step_field_guide": "1. Don full site PPE and verify spotter/barricade assignments before approaching the machine.\n2. Execute the 360-degree walk-around inspection (undercarriage, fluid levels, hydraulic cylinders, ROPS/FOPS, alarms).\n3. For hydraulic servicing, ground all implements, cycle pilot levers with key ON (engine OFF), and verify 0 bar before loosening fittings.\n4. Record all readings and defects in the machine logbook for QR portfolio verification.",
                        "reference_table": {
                            "caption": "Heavy Earth-Moving Role Pathways & Required Modules",
                            "headers": ["Role Pathway", "Required 48h Modules", "Primary Site Responsibility", "Credential Focus"],
                            "rows": [
                                ["Heavy Plant Operator", "Modules 1–7, 11, 12", "Safe excavation, grading, loading & compaction", "Machine-specific operating competence"],
                                ["Hydraulic & Repair Technician", "Modules 1–3, 8–10, 12", "Pump/valve fault-finding, diesel & J1939 repairs", "Hydraulic and engine fault rectification"],
                                ["Fleet Maintenance Technician", "Modules 1–3, 8–11", "250–2000h PM intervals, oil sampling & wear logs", "Preventive maintenance and fleet uptime"],
                                ["Site Safety Supervisor / Crew", "Modules 1–3 + Rescue Drills", "Approach limits, spotter control & emergency rescue", "Site safety supervision & compliance"],
                            ],
                        },
                        "safety_and_traps": "FATAL TRAP: Checking high-pressure hydraulic hoses for leaks with a bare or gloved hand (causes high-pressure fluid injection injury) or opening a fitting before bleeding accumulator pressure to 0 bar.",
                        "diagram_or_visual_guide": "Refer to technical schematic below.",
                        "visual_asset_path": spec["svg"],
                        "visual_caption": f"{mod_title} — Safety Exclusion Zones & Diagnostic Standard.",
                        "real_life_scenario": "During a road-grading project, an operator notices sluggish boom lift and milky hydraulic fluid in the sight glass during the Module 3 walk-around check. Logging the defect immediately prevents pump cavitation failure and saves $14,000 in main piston pump replacement.",
                        "practice_activity": "Complete the 360-degree walk-around defect checklist or hydraulic depressurization sequence and submit signed logbook evidence.",
                        "checkpoint_questions": "What is the minimum clearance from overhead power lines up to 50kV? How must hydraulic accumulators and cylinders be depressurized before opening a fitting?",
                        "structured_quiz": [
                            {
                                "question": "What is the minimum safe limit of approach between any part of an excavator boom and an overhead power line up to 50 kV?",
                                "options": ["0.5 meters", "1.0 meter", "3.0 meters (10 feet) with a dedicated signaler", "No clearance needed if tyres are rubber"],
                                "answer_index": 2,
                                "explanation": "Overhead lines up to 50 kV require at least 3.0 m (10 ft) clearance plus a dedicated signaler whenever operating near the approach zone.",
                            },
                            {
                                "question": "Before loosening a hydraulic hose fitting on an excavator, what sequence is mandatory?",
                                "options": [
                                    "Keep the engine idling so oil circulates",
                                    "Lower all attachments to the ground, shut engine off, cycle pilot controls with key ON, and verify 0 bar on test gauge",
                                    "Loosen the fitting slowly while wearing cloth gloves",
                                    "Only turn off the cab air conditioner",
                                ],
                                "answer_index": 1,
                                "explanation": "Grounding implements, cycling pilot levers with the engine off, and verifying 0 bar eliminates trapped gravitational and accumulator pressure.",
                            },
                        ],
                    },
                )

                quiz, _ = Quiz.objects.update_or_create(
                    title=f"Heavy Plant Checkpoint: {mod_title}",
                    tier=spec["tier"],
                    trade_course=course,
                    trade_module=mod,
                    lesson=lesson,
                    defaults={
                        "instructions": "Answer all site safety, walk-around inspection, and mobile hydraulics scenarios.",
                        "quiz_type": "final_exam" if mod_order == 12 else "module_test",
                        "passing_score_percentage": 75,
                        "time_limit_minutes": 25,
                    },
                )
                for q_idx, q_item in enumerate(lesson.structured_quiz, start=1):
                    opts = q_item["options"]
                    ans_letter = ["A", "B", "C", "D"][q_item["answer_index"]]
                    Question.objects.update_or_create(
                        quiz=quiz,
                        order=q_idx,
                        defaults={
                            "is_scenario_question": True,
                            "text": q_item["question"],
                            "option_a": opts[0],
                            "option_b": opts[1],
                            "option_c": opts[2],
                            "option_d": opts[3],
                            "correct_answer": ans_letter,
                            "explanation": q_item["explanation"],
                        },
                    )

        glossary_entries = [
            {
                "term": "ROPS / FOPS",
                "full_expansion": "Roll-Over / Falling-Object Protective Structure",
                "topic_group": "safety",
                "definition": "Certified cab structural frame engineered to protect the operator during machine rollover or falling debris when worn with a fastened seatbelt.",
                "definition_fr": "Structure de protection contre le retournement et la chute d'objets protégeant l'opérateur attaché.",
                "definition_es": "Estructura de protección contra vuelcos y caída de objetos que protege al operador con cinturón abrochado.",
                "definition_pt": "Estrutura de proteção contra capotamento e queda de objetos que protege o operador com cinto afivelado.",
                "definition_sw": "Muundo wa ulinzi wa kabini dhidi ya kupinduka au kuangukiwa na vitu vizito.",
                "definition_ar": "هيكل حماية المقصورة من الانقلاب والأجسام المتساقطة عند ربط حزام الأمان.",
                "definition_ig": "Okpokoro nchekwa ụgbọ nke na-echebe onye ọkwọ ụgbọ ma igwe tụgharịa ma ọ bụ ihe daa.",
                "field_application": "Never operate a machine if ROPS bolts are corroded, cracked, or modified by unauthorized welding.",
            },
            {
                "term": "Safe Limit of Approach",
                "full_expansion": "Minimum Overhead & Trench Exclusion Clearance",
                "topic_group": "safety",
                "definition": "Legally mandated minimum distance between any machine boom/attachment and energized overhead power lines (>= 3.0m up to 50kV) or unsupported trench edges (>= 1.5x depth).",
                "definition_fr": "Distance minimale obligatoire entre toute partie de l'engin et les lignes électriques aériennes (>= 3,0 m jusqu'à 50 kV) ou bords de tranchée.",
                "definition_es": "Distancia mínima obligatoria entre cualquier parte de la máquina y líneas eléctricas aéreas (>= 3,0 m hasta 50 kV) o bordes de zanja.",
                "definition_pt": "Distância mínima obrigatória entre qualquer parte da máquina e linhas elétricas aéreas (>= 3,0 m até 50 kV) ou bordas de vala.",
                "definition_sw": "Umbali wa chini wa lazima kati ya mtambo na nyaya za umeme za juu (>= mita 3.0) au kingo za mtaro.",
                "definition_ar": "المسافة الدنيا الإلزامية بين ذراع المعدة وخطوط الكهرباء العلوية (>= 3 أمتار) أو حواف الخنادق.",
                "definition_ig": "Oke ohere kacha nta dị n'etiti igwe na waya ọkụ dị n'elu (>= mita 3.0) ma ọ bụ ọnụ olulu.",
                "field_application": "Requires a dedicated spotter whenever working near overhead conductors or blind corners.",
            },
            {
                "term": "Case-Drain Flow",
                "full_expansion": "Internal Hydraulic Pump/Motor Leakage Return",
                "topic_group": "diagnostics",
                "definition": "Controlled internal bypass oil returning from a variable-displacement piston pump or travel motor housing to the tank; rising flow indicates internal wear.",
                "definition_fr": "Débit de fuite interne d'une pompe à pistons retournant au réservoir ; une augmentation signale une usure interne.",
                "definition_es": "Flujo de fuga interna de una bomba de pistones que regresa al tanque; su aumento indica desgaste interno.",
                "definition_pt": "Fluxo de drenagem interna de uma bomba de pistões de volta ao tanque; o aumento indica desgaste interno.",
                "definition_sw": "Mtiririko wa ndani wa mafuta kutoka kwenye pampu ya pistoni kurudi kwenye tangi unaoonyesha uchakavu.",
                "definition_ar": "تدفق التسريب الداخلي من مضخة المكبس إلى الخزان؛ وزيادته تدل على تآكل داخلي.",
                "definition_ig": "Mmanụ na-esi n'ime mgbapụta piston alaghachi na tankị; ịba ụba ya na-egosi nbibi n'ime.",
                "field_application": "Measured with a flow meter during Module 8 diagnostics before condemn-replacing expensive piston pumps.",
            },
        ]

        for idx, g in enumerate(glossary_entries, start=1):
            TradeGlossaryTerm.objects.update_or_create(
                course=created_courses["tier_1"],
                term=g["term"],
                defaults={
                    "category": cat,
                    "topic_group": g["topic_group"],
                    "full_expansion": g["full_expansion"],
                    "definition": g["definition"],
                    "definition_fr": g["definition_fr"],
                    "definition_es": g["definition_es"],
                    "definition_pt": g["definition_pt"],
                    "definition_sw": g["definition_sw"],
                    "definition_ar": g["definition_ar"],
                    "definition_ig": g["definition_ig"],
                    "field_application": g["field_application"],
                    "available_from_tier_1": True,
                    "order": idx,
                },
            )

        existing_pillar = (
            RoadmapCourse.objects.exclude(pillar="")
            .values_list("pillar", flat=True)
            .first()
            or "vocational"
        )
        valid_fields = {f.name for f in RoadmapCourse._meta.get_fields() if getattr(f, "concrete", False) and not f.many_to_many}
        raw_defaults = {
            "title": "Heavy Earth-Moving Equipment: Operations, Mobile Hydraulics & Fleet Maintenance (12 Modules)",
            "pillar": existing_pillar,
            "sub_category": "Construction, Mining, Mobile Hydraulics & Heavy Plant",
            "trade_outcome": "Certified Heavy Plant Operator, Mobile Hydraulic & Repair Technician, Fleet Preventive Maintenance Technician, or Site Safety Supervisor",
            "search_synonyms": "excavator, bulldozer, motor grader, wheel loader, articulated dump truck, mobile hydraulics, NCCER, Skilled Trades Ontario, MEM27017, heavy plant",
            "tier_scope": "Tier 1 Free (Modules 1–3) + Tier 2 Operator Yard Skills (Modules 4–7) + Tier 3 Hydraulics, Diesel & Capstone (Modules 8–12)",
            "duration_hours": 576,
            "is_free_tier": True,
            "is_low_data_friendly": True,
            "startup_tool_cost": "$450 PPE, Track/Tyre Gauge & Walk-Around Inspection Kit (Tier 1); $3,200 600-Bar Hydraulic & J1939 Diagnostic Kit (Tier 3)",
            "startup_capital_estimate": "$4,500 Mobile Hydraulic Hose & Field Service Van Starter Kit",
            "languages_available": ["en", "fr", "es", "pt", "sw", "ar", "ig"],
            "collection_tags": ["heavy-plant", "earth-moving", "hydraulics", "construction", "mining"],
            "development_status": "live",
            "sponsorship_budget_ngn": 68000000,
            "sponsorship_budget_usd": 45000,
            "sponsorship_deliverables": "12 x 48-hour modular training across 4 role pathways (Operator, Repair Tech, Maintenance Tech, Safety Crew), pre-yard desktop simulators, 60-second visual procedure reels, 600-bar hydraulic test benches, and distributor yard practical assessments.",
            "oem_manual_reference": "Modelled on NCCER Heavy Equipment Operations, Skilled Trades Ontario Heavy Equipment Operator/Technician standards, and Australian MEM27017 Mobile Plant Hydraulics fault-finding benchmarks.",
            "safety_framework_summary": "MANDATORY SITE & STORED-ENERGY GATES: >= 3.0m overhead power-line approach clearance (up to 50kV) with dedicated spotter, >= 1.5x trench-depth setback, ROPS/FOPS seatbelt lock, and zero-bar hydraulic accumulator depressurization before opening fittings.",
            "requires_regulator_signoff": True,
            "safety_endorsed_by": "Federal Ministry of Works / COREN Heavy Plant & Occupational Safety Standard",
            "linked_trade_course": created_courses["tier_1"],
            "summary": "12 x 48-hour modules (576h total) spanning site safety, 360-degree walk-around inspections, excavator/dozer/grader/loader/roller operations, 600-bar mobile hydraulics diagnostics, J1939 electro-hydraulics, and 250–2000h fleet preventive maintenance.",
        }
        RoadmapCourse.objects.update_or_create(
            slug="heavy-earth-moving-equipment-operations-hydraulics",
            defaults={k: v for k, v in raw_defaults.items() if k in valid_fields},
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Seeded Heavy Earth-Moving Equipment ({len(created_courses)} tiers covering all 12 modules), "
                f"{len(glossary_entries)} 7-language glossary terms, and live RoadmapCourse prospectus."
            )
        )