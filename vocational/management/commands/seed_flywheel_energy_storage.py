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
    help = "Seed the 5-course Flywheel Energy Storage curriculum across Foundation, Practitioner, and Advanced tiers."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="flywheel-kinetic-energy-storage",
            defaults={
                "name": "Flywheel Kinetic Energy Storage & Hybrid Microgrids",
                "name_fr": "Stockage d'énergie cinétique par volant d'inertie et micro-réseaux hybrides",
                "name_es": "Almacenamiento de energía cinética por volante de inercia y microrredes híbridas",
                "name_pt": "Armazenamento de energia cinética por volante de inércia e microrredes híbridas",
                "name_sw": "Uhifadhi wa Nishati ya Flywheel na Gridi Ndogo Mseto",
                "name_ar": "تخزين الطاقة الحركية بالحدافة والشبكات الصغيرة الهجينة",
                "name_ig": "Nchekwa Ike Flywheel na Microgrid Ngwakọ",
                "description": "Five 48-hour courses taking learners from energy storage fundamentals to OEM-compliant flywheel installation, solar-flywheel microgrid design, bench simulation, and Energy-as-a-Service financing.",
                "logo_svg_or_icon": "bi-arrow-repeat",
            },
        )

        courses_spec = [
            {
                "slug": "flywheel-energy-storage-basics-t1",
                "tier": "tier_1",
                "is_free_tier": True,
                "level": "Foundation",
                "duration_hours": 48,
                "pillar_tag": "Cybergogy & Tech",
                "title": "Flywheel Course 1: Energy Storage Basics — Flywheel vs Battery",
                "title_fr": "Cours Flywheel 1 : Bases du stockage d'énergie — Volant d'inertie vs Batterie",
                "title_es": "Curso Flywheel 1: Fundamentos de almacenamiento — Volante de inercia vs Batería",
                "title_pt": "Curso Flywheel 1: Fundamentos de armazenamento — Volante de inércia vs Bateria",
                "title_sw": "Kozi ya Flywheel 1: Misingi ya Uhifadhi wa Nishati — Flywheel dhidi ya Betri",
                "title_ar": "دورة الحدافة 1: أساسيات تخزين الطاقة — الحدافة مقابل البطارية",
                "title_ig": "Ọmụmụ Flywheel 1: Ntọala Nchekwa Ike — Flywheel na Batrị",
                "description": "Understand why storage matters for African power systems, why a flywheel stores rather than generates electricity (E = 1/2 I w^2), and when a flywheel outperforms lead-acid and lithium-ion batteries.",
                "credential_awarded": "Tier 1 Readiness Record — Energy Storage & Flywheel Fundamentals",
                "required_tools": "Digital Multimeter, Optical Tachometer (for low-speed bench demo), Stopwatch, Battery-vs-Flywheel Lifecycle Comparison Worksheet.",
                "safety_guidelines": "CORE RULE: A flywheel does NOT generate electricity; it stores kinetic energy via a motor-generator. Never touch rotating parts or open any sealed rotor housing.",
                "field_tips_summary": "Compare storage on cost per kWh delivered over full lifetime cycles—not upfront sticker price alone.",
                "course_glossary_overview": "Covers Kinetic Energy (E = 1/2 I w^2), Moment of Inertia, Cycle Life, Depth of Discharge, and Motor-Generator Bi-Directional Conversion.",
                "svg": "vocational/diagrams/flywheel_architecture_sealed_rotor.svg",
                "modules": [
                    (1, "Module 1: Why Storage Matters & Rotational Energy Physics (E = 1/2 I w^2)", "Grid gaps, diesel dependence, power vs. energy, and how a rotor stores kinetic energy."),
                    (2, "Module 2: Storage Technologies, Flywheel Types & African Microgrid Case Studies", "Comparing lead-acid, LiFePO4, supercapacitors, and flywheels (Marsabit Kenya case study)."),
                ],
            },
            {
                "slug": "flywheel-technician-oem-commissioning-t2",
                "tier": "tier_2",
                "is_free_tier": False,
                "level": "Practitioner",
                "duration_hours": 48,
                "pillar_tag": "Vocational & Trade",
                "title": "Flywheel Course 2: Flywheel Technician — Installation, Commissioning & Fault Finding",
                "title_fr": "Cours Flywheel 2 : Technicien volant d'inertie — Installation, mise en service et diagnostic",
                "title_es": "Curso Flywheel 2: Técnico de volantes de inercia — Instalación, puesta en marcha y diagnóstico",
                "title_pt": "Curso Flywheel 2: Técnico de volantes de inércia — Instalação, comissionamento e diagnóstico",
                "title_sw": "Kozi ya Flywheel 2: Fundi wa Flywheel — Ufungaji, Uwashaji na Utambuzi wa Hitilafu",
                "title_ar": "دورة الحدافة 2: فني الحدافة — التركيب والتشغيل واكتشاف الأعطال",
                "title_ig": "Ọmụmụ Flywheel 2: Onye Ọrụ Flywheel — Ntinye, Nmalite na Nchọpụta Nsogbu",
                "description": "Install, commission, maintain, and fault-find flywheel energy storage units to OEM procedures (Umuahia Hub & partner sites) while strictly respecting the sealed-rotor boundary.",
                "credential_awarded": "Tier 2 Practitioner Credential — Certified Flywheel Field Technician",
                "required_tools": "LOTO Padlock & Tag Kit, Vibration Meter, Thermal Imaging Camera, Vacuum Pressure Gauge Reader, Insulated 1000V Hand Tools, Torque Wrench, OEM Commissioning Logbook.",
                "safety_guidelines": "STRICT OEM BOUNDARY: Learners and field technicians NEVER open the sealed rotor chamber. Work is strictly limited to external housings, cooling loops, vacuum gauges, controllers, and power electronics.",
                "field_tips_summary": "Baseline vibration and bearing temperature logs during initial spin-up commissioning are the single best early-warning diagnostic tool.",
                "course_glossary_overview": "Covers Vacuum Containment Integrity, Vibration Spectrum Baseline, LOTO Spin-Down Verification, and OEM Warranty Escalation.",
                "svg": "vocational/diagrams/flywheel_architecture_sealed_rotor.svg",
                "modules": [
                    (1, "Module 1: High-Speed Rotor Hazards, LOTO & Site Installation", "Containment rules, foundations, anchoring, ventilation/cooling, and DC/AC busbar wiring."),
                    (2, "Module 2: Commissioning, Preventive Maintenance & Fault Decision Trees", "Spin-up vibration/thermal baselines, vacuum checks, controller alarms, and OEM escalation."),
                ],
            },
            {
                "slug": "solar-flywheel-microgrid-design-t3",
                "tier": "tier_3",
                "is_free_tier": False,
                "level": "Advanced",
                "duration_hours": 48,
                "pillar_tag": "Cybergogy & Tech",
                "title": "Flywheel Course 3: Solar + Flywheel Microgrid Design & Hybrid Sizing",
                "title_fr": "Cours Flywheel 3 : Conception de micro-réseaux Solaire + Volant d'inertie",
                "title_es": "Curso Flywheel 3: Diseño de microrredes Solar + Volante de inercia",
                "title_pt": "Curso Flywheel 3: Projeto de microrredes Solar + Volante de inércia",
                "title_sw": "Kozi ya Flywheel 3: Usanifu wa Gridi Ndogo ya Sola + Flywheel",
                "title_ar": "دورة الحدافة 3: تصميم الشبكات الصغيرة الهجينة بالطاقة الشمسية والحدافة",
                "title_ig": "Ọmụmụ Flywheel 3: Nhazi Microgrid Anyanwụ + Flywheel",
                "description": "Design hybrid solar-plus-storage microgrids pairing fast sub-second flywheels for power stabilization and synthetic inertia with batteries or generators for bulk energy.",
                "credential_awarded": "Tier 3 Advanced Credential — Hybrid Microgrid & Inertia Systems Designer",
                "required_tools": "Solar Irradiance & Load Profile Spreadsheet Model, HOMER-Compatible Simulation Dataset, Single-Line Diagram CAD Template.",
                "safety_guidelines": "Verify grid-forming inverter anti-islanding protection and frequency ride-through settings before commissioning hybrid busbars.",
                "field_tips_summary": "Size the flywheel for peak power (kW) and fast cloud/motor transients, and size the battery bank for steady overnight energy (kWh).",
                "course_glossary_overview": "Covers Synthetic Inertia, AC vs. DC Coupling, Frequency Ride-Through, and Hybrid Power-vs-Energy Decoupling.",
                "svg": "vocational/diagrams/solar_flywheel_hybrid_microgrid.svg",
                "modules": [
                    (1, "Module 1: Load Surveys, Resource Assessment & Hybrid Architecture", "PV/wind variability, AC/DC coupling, grid-forming inverters, and synthetic inertia."),
                    (2, "Module 2: Decoupled Power/Energy Sizing, Simulation & Clinic/Telecom Capstone", "Sizing flywheel kW vs. battery kWh, sensitivity modelling, and Marsabit benchmark defense."),
                ],
            },
            {
                "slug": "flywheel-build-simulator-lab-t3",
                "tier": "tier_3",
                "is_free_tier": False,
                "level": "Advanced",
                "duration_hours": 48,
                "pillar_tag": "Vocational & Trade",
                "title": "Flywheel Course 4: Flywheel Build and Simulator Lab",
                "title_fr": "Cours Flywheel 4 : Laboratoire de construction et simulation de volant d'inertie",
                "title_es": "Curso Flywheel 4: Laboratorio de construcción y simulación de volantes de inercia",
                "title_pt": "Curso Flywheel 4: Laboratório de construção e simulação de volantes de inércia",
                "title_sw": "Kozi ya Flywheel 4: Maabara ya Ujenzi na Uigaji wa Flywheel",
                "title_ar": "دورة الحدافة 4: مختبر بناء ومحاكاة الحدافة",
                "title_ig": "Ọmụmụ Flywheel 4: Ụlọ Nnwale Nrụpụta na Simulator Flywheel",
                "description": "Design, balance, and test a low-speed contained bench flywheel model with brushless motor-generator electronics, then simulate full-scale charge-discharge losses.",
                "credential_awarded": "Tier 3 Advanced Credential — Electromechanical Storage Prototyping & Simulation",
                "required_tools": "Contained Low-Speed Bench Rig, Brushless Motor-Generator, Rectifier/Inverter Controller, Digital Tachometer, Current/Voltage Datalogger, Dynamic Balancing Weights.",
                "safety_guidelines": "MANDATORY CONTAINMENT & RPM CAP: Bench rotors operate ONLY inside instructor-approved containment enclosures and strictly below maximum instructor-set RPM limits.",
                "field_tips_summary": "Static and dynamic rotor balancing before spin-up cuts bearing friction losses dramatically and prevents destructive harmonic resonance.",
                "course_glossary_overview": "Covers Moment of Inertia Geometry, Dynamic Rotor Balancing, Aerodynamic Drag Losses, and Spin-Down Coasting Decay.",
                "svg": "vocational/diagrams/flywheel_architecture_sealed_rotor.svg",
                "modules": [
                    (1, "Module 1: Rotor Physics, Materials, Bearings & Containment Engineering", "Mass-radius geometry, steel vs. composite stress limits, and containment housing design."),
                    (2, "Module 2: Brushless Motor-Generator Bench Build & Solar Charge-Discharge Simulation", "Low-speed spin-up/spin-down logging, loss modelling, and technical lab report."),
                ],
            },
            {
                "slug": "flywheel-eaas-business-financing-t2",
                "tier": "tier_2",
                "is_free_tier": False,
                "level": "Practitioner",
                "duration_hours": 48,
                "pillar_tag": "Andragogy & Business",
                "title": "Flywheel Course 5: Energy-as-a-Service (EaaS) Business and Financing",
                "title_fr": "Cours Flywheel 5 : Modèles commerciaux et financement Energy-as-a-Service (EaaS)",
                "title_es": "Curso Flywheel 5: Negocios y financiamiento Energy-as-a-Service (EaaS)",
                "title_pt": "Curso Flywheel 5: Negócios e financiamento Energy-as-a-Service (EaaS)",
                "title_sw": "Kozi ya Flywheel 5: Biashara na Ufadhili wa Nishati kama Huduma (EaaS)",
                "title_ar": "دورة الحدافة 5: نماذج أعمال وتمويل الطاقة كخدمة (EaaS)",
                "title_ig": "Ọmụmụ Flywheel 5: Azụmahịa na Ego Energy-as-a-Service (EaaS)",
                "description": "Turn flywheel and hybrid solar storage into bankable Energy-as-a-Service enterprises: levelized cost per kWh-cycle, diesel displacement ROI, blended finance, and OEM partnerships.",
                "credential_awarded": "Tier 2 Practitioner Credential — Clean Energy EaaS Venture & Financing Specialist",
                "required_tools": "Levelized Cost of Storage (LCOS) Financial Spreadsheet Model, Diesel Displacement ROI Calculator, Investor Pitch & Blended-Finance Proposal Template.",
                "safety_guidelines": "Include mandatory OEM maintenance SLA reserves, spare-parts escrow, and local electrical standards compliance in every commercial EaaS contract.",
                "field_tips_summary": "Target high-cycle commercial loads—telecom towers, health clinics, cold-storage hubs, and factories—where diesel fuel displacement pays back capital fastest.",
                "course_glossary_overview": "Covers Levelized Cost of Storage (LCOS), Energy-as-a-Service (EaaS), Pay-As-You-Go Metering, Carbon Finance, and Blended DFI Funding.",
                "svg": "vocational/diagrams/solar_flywheel_hybrid_microgrid.svg",
                "modules": [
                    (1, "Module 1: African Storage Markets, High-Cycle Customer Segments & LCOS Economics", "Telecom towers, clinics, mines, factories, cost per kWh-cycle, and diesel savings."),
                    (2, "Module 2: EaaS Contracts, Blended Financing, OEM Agreements & Investor Pitch", "Leasing/PAYG structures, grants/DFI/carbon finance, local content, and 10-minute pitch."),
                ],
            },
        ]

        created_courses = {}
        for idx, spec in enumerate(courses_spec, start=1):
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
                    "is_featured": idx in (1, 5),
                },
            )
            created_courses[idx] = course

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
                        "title": f"{mod_title} — Core Field & Lab Standard",
                        "is_free_preview": spec["is_free_tier"] and mod_order == 1,
                        "estimated_minutes": 45,
                        "learning_objectives": f"1. Master {mod_title} within the {spec['pillar_tag']} pillar.\n2. Enforce the OEM sealed-rotor safety rule.\n3. Complete the 40% theory / 60% practical lab benchmark (>= 70% pass).",
                        "why_it_matters": "Reliable power across African clinics, telecom towers, and microgrids requires fast-response kinetic storage paired with safe installation and bankable EaaS models.",
                        "core_explanation": "A flywheel does not generate electricity—it stores electrical energy as rotational kinetic energy (E = 1/2 I w^2) via a bi-directional motor-generator inside a low-friction vacuum enclosure.",
                        "step_by_step_field_guide": "1. Verify LOTO isolation and confirm the sealed rotor chamber remains unopened.\n2. Record baseline RPM, vacuum pressure, bearing temperature, and DC/AC bus voltages.\n3. Execute the module practical worksheet or simulator run and log results for QR transcript verification.",
                        "reference_table": {
                            "caption": "Flywheel vs. Electrochemical Battery Operational Comparison",
                            "headers": ["Parameter", "Flywheel Energy Storage", "Lithium-Ion (LiFePO4)", "Lead-Acid"],
                            "rows": [
                                ["Cycle Life", "100,000+ full cycles (20+ yrs)", "3,000–6,000 cycles", "500–1,200 cycles"],
                                ["Response Time", "< 10 milliseconds", "50–200 milliseconds", "100–300 milliseconds"],
                                ["Ambient Temp Tolerance", "-10°C to +50°C (no cooling penalty)", "Degrades rapidly above 35°C", "Severe life loss above 30°C"],
                                ["Best Microgrid Role", "Peak power, synthetic inertia & transients", "Multi-hour overnight bulk energy", "Low-cost backup only"],
                            ],
                        },
                        "safety_and_traps": "ZERO-TOLERANCE SAFETY RULE: Never open a sealed flywheel rotor housing. Only OEM-authorized engineers service internal rotor assemblies.",
                        "diagram_or_visual_guide": "Refer to technical schematic below.",
                        "visual_asset_path": spec["svg"],
                        "visual_caption": f"{spec['title']} — System Architecture & Safety Boundary.",
                        "real_life_scenario": "At a hybrid wind-solar-diesel microgrid modeled on Marsabit (Kenya), adding a flywheel absorbs second-by-second wind gusts and motor inrush, allowing diesel generators to shut off safely during high-renewable periods.",
                        "practice_activity": "Complete the module practical/simulation worksheet and log measured values for >= 70% competency grading.",
                        "checkpoint_questions": "Does a flywheel generate electricity or store it? Who is authorized to open a sealed flywheel rotor chamber?",
                        "structured_quiz": [
                            {
                                "question": "Which statement accurately describes how a flywheel energy storage system works?",
                                "options": [
                                    "It generates new electricity chemically like a fuel cell",
                                    "It stores electrical energy as rotational kinetic energy (E = 1/2 I w^2) and returns it through a motor-generator",
                                    "It requires opening the rotor chamber weekly to lubricate the vacuum",
                                    "It can only discharge once every 24 hours",
                                ],
                                "answer_index": 1,
                                "explanation": "A flywheel does not generate electricity; it stores kinetic energy in a spinning rotor and converts it back via a motor-generator.",
                            },
                            {
                                "question": "Who is permitted to open a sealed flywheel rotor assembly?",
                                "options": [
                                    "Any Tier 1 student during practical lab",
                                    "Site security guards",
                                    "Only OEM-authorized staff following factory procedures",
                                    "Any electrician with a standard wrench",
                                ],
                                "answer_index": 2,
                                "explanation": "Strict safety rule across all 5 courses: only OEM-authorized staff may open a sealed rotor assembly.",
                            },
                        ],
                    },
                )

                quiz, _ = Quiz.objects.update_or_create(
                    title=f"Course {idx} Checkpoint: {mod_title}",
                    tier=spec["tier"],
                    trade_course=course,
                    trade_module=mod,
                    lesson=lesson,
                    defaults={
                        "instructions": "Pass threshold: 70% overall weighted score toward QR-verifiable SC-CERT credential.",
                        "quiz_type": "final_exam" if mod_order == 2 else "module_test",
                        "passing_score_percentage": 70,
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
                "term": "Kinetic Rotational Energy",
                "full_expansion": "E = 1/2 I w^2",
                "topic_group": "theory",
                "definition": "Mechanical energy stored in a rotating mass, proportional to its moment of inertia (I) and the square of its angular velocity (w).",
                "definition_fr": "Énergie mécanique stockée dans une masse en rotation, proportionnelle au moment d'inertie (I) et au carré de la vitesse angulaire (w).",
                "definition_es": "Energía mecánica almacenada en una masa giratoria, proporcional a su momento de inercia (I) y al cuadrado de su velocidad angular (w).",
                "definition_pt": "Energia mecânica armazenada numa massa em rotação, proporcional ao momento de inércia (I) e ao quadrado da velocidade angular (w).",
                "definition_sw": "Nishati ya mwendo iliyohifadhiwa kwenye gurudumu linalozunguka (E = 1/2 I w^2).",
                "definition_ar": "الطاقة الميكانيكية المخزنة في كتلة دوارة وتتناسب طردياً مع عزم القصور الذاتي ومربع السرعة الزاوية.",
                "definition_ig": "Ike mmegharị echekwara n'ime wiil na-agbagharị (E = 1/2 I w^2).",
                "field_application": "Doubling rotor angular speed quadruples stored energy without adding rotor mass.",
            },
            {
                "term": "Synthetic Inertia",
                "full_expansion": "Fast Sub-Second Grid Frequency Stabilization",
                "topic_group": "equipment",
                "definition": "Rapid active power injection or absorption from a flywheel inverter within milliseconds to arrest frequency drops when clouds shade solar PV or heavy motors start.",
                "definition_fr": "Injection ou absorption rapide de puissance active par un volant d'inertie en quelques millisecondes pour stabiliser la fréquence du micro-réseau.",
                "definition_es": "Inyección o absorción rápida de potencia activa desde un volante de inercia en milisegundos para estabilizar la frecuencia de la microrred.",
                "definition_pt": "Injeção ou absorção rápida de potência ativa por um volante de inércia em milissegundos para estabilizar a frequência da microrrede.",
                "definition_sw": "Uingizaji wa haraka wa nguvu ya umeme kutoka kwa flywheel ndani ya milisekunde ili kuimarisha masafa ya gridi ndogo.",
                "definition_ar": "ضخ أو امتصاص سريع للقدرة الفعالة من الحدافة خلال أجزاء من الثانية لتثبيت تردد الشبكة الصغيرة.",
                "definition_ig": "Ntinye ike ngwa ngwa sitere na flywheel n'ime millisecond iji mee ka ugboro ọkụ kwụsie ike.",
                "field_application": "Prevents microgrid brownouts and protects battery banks from high-C-rate stress.",
            },
            {
                "term": "LCOS",
                "full_expansion": "Levelized Cost of Storage (per kWh-cycle)",
                "topic_group": "business",
                "definition": "Total lifetime capital, installation, and maintenance cost of a storage asset divided by total cumulative kWh delivered across all cycles.",
                "definition_fr": "Coût total d'investissement et de maintenance d'un système de stockage divisé par le total cumulé de kWh délivrés sur sa durée de vie.",
                "definition_es": "Costo total de capital y mantenimiento de un sistema de almacenamiento dividido por los kWh acumulados entregados en su vida útil.",
                "definition_pt": "Custo total de capital e manutenção de um sistema de armazenamento dividido pelos kWh acumulados entregues ao longo da vida útil.",
                "definition_sw": "Gharama ya jumla ya uwekezaji na matengenezo ya hifadhi ikigawanywa na jumla ya kWh zilizotolewa katika maisha yake yote.",
                "definition_ar": "إجمالي تكلفة رأس المال والصيانة لنظام التخزين مقسوماً على إجمالي الكيلوواط ساعة المسلّمة طوال عمره التشغيلي.",
                "definition_ig": "Mkpokọta ego itinye ego na ndozi nke nchekwa ike kewara site na mkpokọta kWh ọ nyere n'oge ndụ ya niile.",
                "field_application": "Flywheels achieve lower LCOS than batteries in high-cycle daily stabilization applications.",
            },
        ]

        for idx, g in enumerate(glossary_entries, start=1):
            TradeGlossaryTerm.objects.update_or_create(
                course=created_courses[1],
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
            "title": "Flywheel Kinetic Energy Storage, Hybrid Microgrids & EaaS (5-Course Track)",
            "pillar": existing_pillar,
            "sub_category": "Clean Energy, Kinetic Storage & Hybrid Microgrids",
            "trade_outcome": "Certified Flywheel Field Technician, Hybrid Solar-Flywheel Microgrid Designer, and Energy-as-a-Service (EaaS) Venture Operator",
            "search_synonyms": "flywheel energy storage, kinetic battery, synthetic inertia, solar hybrid microgrid, EaaS, Energiestro, ABB, Amber Kinetics, Stornetic, Piller",
            "tier_scope": "Tier 1 Free (Course 1) + Tier 2 Practitioner (Courses 2 & 5) + Tier 3 Advanced (Courses 3 & 4)",
            "duration_hours": 240,
            "is_free_tier": True,
            "is_low_data_friendly": True,
            "startup_tool_cost": "$0 for Courses 1 & 5 (Immediate Launch); $18,500 Hub Lab Kit for Courses 2–4",
            "startup_capital_estimate": "$1,200 EaaS Commercial Audit & Metering Starter Kit",
            "languages_available": ["en", "fr", "es", "pt", "sw", "ar", "ig"],
            "collection_tags": ["clean-energy", "microgrids", "flywheel", "eaas", "umuahia-hub"],
            "development_status": "live",
            "sponsorship_budget_ngn": 42500000,
            "sponsorship_budget_usd": 28500,
            "sponsorship_deliverables": "Immediate zero-hardware rollout of Course 1 (Energy Storage Basics) and Course 5 (EaaS Business & Financing), followed by Umuahia Hub commissioning of OEM sealed flywheel training rigs, vibration/thermal diagnostic kits, and low-speed contained bench simulators for Courses 2–4.",
            "oem_manual_reference": "Aligned with Energiestro VOSS, ABB PowerStore, Amber Kinetics M32, Stornetic DuraStor, and Piller POWERBRIDGE OEM commissioning & sealed-rotor warranty boundaries.",
            "safety_framework_summary": "ZERO-TOLERANCE SEALED ROTOR RULE: Learners and field technicians never open sealed vacuum rotor housings. All practical work enforces LOTO spin-down verification, external cooling/vacuum monitoring, and instructor-capped low-speed bench containment.",
            "requires_regulator_signoff": True,
            "safety_endorsed_by": "NEMSA / COREN Electrical & Kinetic Containment Safety Review",
            "linked_trade_course": created_courses[1],
            "summary": "5 x 48-hour courses (240h total) taking learners from energy storage fundamentals and EaaS financing (immediate zero-hardware launch) to OEM-compliant flywheel commissioning, solar-flywheel hybrid microgrid design, and contained bench simulation.",
        }
        RoadmapCourse.objects.update_or_create(
            slug="flywheel-kinetic-energy-storage-microgrids",
            defaults={k: v for k, v in raw_defaults.items() if k in valid_fields},
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Seeded all {len(created_courses)} Flywheel Energy Storage courses, "
                f"{len(glossary_entries)} 7-language glossary terms, and live RoadmapCourse prospectus."
            )
        )