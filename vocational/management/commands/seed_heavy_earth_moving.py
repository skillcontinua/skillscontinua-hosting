from django.core.management.base import BaseCommand
from django.db import transaction

from assessments.models import Question, Quiz
from partnerships.models import PartnerOrganization, RoadmapCourse
from vocational.models import (
    TradeCategory,
    TradeCourse,
    TradeGlossaryTerm,
    TradeLesson,
    TradeModule,
)


def _get_or_create_safety_partner(name, org_type="regulator"):
    valid = {
        f.name
        for f in PartnerOrganization._meta.get_fields()
        if getattr(f, "concrete", False) and not f.many_to_many
    }
    defaults = {
        "organization_type": org_type,
        "org_type": org_type,
        "sector": "Heavy Plant & Occupational Safety",
        "country": "Nigeria",
        "is_verified": True,
        "description": f"Heavy equipment safety and standards benchmark: {name}.",
    }
    obj, _ = PartnerOrganization.objects.get_or_create(
        name=name,
        defaults={k: v for k, v in defaults.items() if k in valid},
    )
    return obj


class Command(BaseCommand):
    help = "Seed Heavy Earth-Moving Equipment 12-module curriculum with stage-native safety standards, 7-language glossaries, and native tool usage mastery."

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
                "description": "12-module heavy earth-moving programme modelled on NCCER, Skilled Trades Ontario, and Australian MEM hydraulic standards—with stage-native safety standards, 7-language glossaries, and full native tool usage mastery.",
                "logo_svg_or_icon": "bi-truck-flatbed",
            },
        )

        tiers_spec = [
            {
                "slug": "heavy-earth-moving-foundation-t1",
                "tier": ("tier_1")[:20],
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
                "required_tools": "ANSI Class 3 High-Vis Vest & Hard Hat, Tyre Tread & Track Pitch Gauge, Digital Tyre Pressure Gauge, LOTO Padlock & Hasp, Walk-Around Daily Defect Logbook.",
                "tool_mastery_guide": (
                    "1. TRACK PITCH & TYRE TREAD DEPTH GAUGE: Measure across 4 track links (center-to-center pin pitch) and compare against OEM wear-limit chart; measure OTR tyre tread grooves at 3 circumferential points.\n"
                    "2. HEAVY-DUTY OTR TYRE PRESSURE GAUGE: Stand to the side of the wheel rim (never directly in front of lock-ring) when checking cold inflation bar/PSI.\n"
                    "3. LOTO PADLOCK & BATTERY DISCONNECT HASP: Isolate master battery disconnect switch, attach personal padlock + danger tag, and test starter key to verify zero crank.\n"
                    "4. WALK-AROUND DAILY DEFECT LOGBOOK: Record fluid sight-glass levels, hose/cylinder condition, ROPS bolt integrity, and sign off 'Safe to Operate' vs. 'Tag Out'."
                ),
                "safety_guidelines": "STAGE 1 NATIVE SAFETY STANDARD: 1) Maintain >= 3.0m (10 ft) clearance from overhead power lines up to 50kV with a dedicated signaler. 2) Keep tracks/outriggers >= 1.5x trench depth from edges. 3) Use Three-Point Contact when mounting and fasten ROPS/FOPS seatbelt before engine crank.",
                "field_tips_summary": "Follow Ontario's practical standard: complete a structured 360-degree ground walk-around before mounting, warm up hydraulics at low idle, and log every defect before signing off.",
                "course_glossary_overview": "Stage 1 Native Glossary: ROPS / FOPS, Safe Limit of Approach, and Three-Point Contact.",
                "svg": "vocational/diagrams/heavy_earth_moving_site_safety.svg",
                "modules": [
                    (1, "Module 1 (48h): Site Safety, Overhead Approach Limits & Hazard Awareness", "Fire safety, PPE, ground/slope stability, overhead power lines, underground utilities, hand signals, spotters, and rollover rescue."),
                    (2, "Module 2 (48h): Machine Anatomy, Decals & Native Inspection Tool Mastery", "Dozers, excavators, wheel loaders, motor graders, compactors, and articulated dump trucks; reading OEM decals and using track/tyre/LOTO tools."),
                    (3, "Module 3 (48h): Pre-Start Walk-Around Inspection, Warm-Up & Post-Operation Procedures", "360-degree walk-around checklist, fluid compartments, tracks/tyres, warm-up/cool-down sequence, and defect reporting."),
                ],
                "glossary": [
                    ("ROPS / FOPS", "Roll-Over / Falling-Object Protective Structure", "safety", "Certified cab structural frame engineered to protect the operator during machine rollover or falling debris when worn with a fastened seatbelt.", "Structure de protection contre le retournement et la chute d'objets protégeant l'opérateur attaché.", "Estructura de protección contra vuelcos y caída de objetos que protege al operador con cinturón abrochado.", "Estrutura de proteção contra capotamento e queda de objetos que protege o operador com cinto afivelado.", "Muundo wa ulinzi wa kabini dhidi ya kupinduka au kuangukiwa na vitu vizito.", "هيكل حماية المقصورة من الانقلاب والأجسام المتساقطة عند ربط حزام الأمان.", "Okpokoro nchekwa ụgbọ nke na-echebe onye ọkwọ ụgbọ ma igwe tụgharịa ma ọ bụ ihe daa.", "Never operate a machine if ROPS bolts are corroded, cracked, or modified by unauthorized welding."),
                    ("Safe Limit of Approach", "Minimum Overhead & Trench Exclusion Clearance", "safety", "Legally mandated minimum distance between any machine boom/attachment and energized overhead power lines (>= 3.0m up to 50kV) or unsupported trench edges (>= 1.5x depth).", "Distance minimale obligatoire entre toute partie de l'engin et les lignes électriques aériennes (>= 3,0 m jusqu'à 50 kV) ou bords de tranchée.", "Distancia mínima obligatoria entre cualquier parte de la máquina y líneas eléctricas aéreas (>= 3,0 m hasta 50 kV) o bordes de zanja.", "Distância mínima obrigatória entre qualquer parte da máquina e linhas elétricas aéreas (>= 3,0 m até 50 kV) ou bordas de vala.", "Umbali wa chini wa lazima kati ya mtambo na nyaya za umeme za juu (>= mita 3.0) au kingo za mtaro.", "المسافة الدنيا الإلزامية بين ذراع المعدة وخطوط الكهرباء العلوية (>= 3 أمتار) أو حواف الخنادق.", "Oke ohere kacha nta dị n'etiti igwe na waya ọkụ dị n'elu (>= mita 3.0) ma ọ bụ ọnụ olulu.", "Requires a dedicated spotter whenever working near overhead conductors or blind corners."),
                    ("Three-Point Contact", "Mounting & Dismounting Fall-Prevention Rule", "safety", "Maintaining either two hands and one foot or two feet and one hand in firm contact with machine grab rails and steps at all times.", "Maintien permanent de deux mains et un pied ou deux pieds et une main sur les poignées et marches.", "Mantener siempre dos manos y un pie o dos pies y una mano en contacto firme con pasamanos y peldaños.", "Manter sempre duas mãos e um pé ou dois pés e uma mão em contacto firme com corrimãos e degraus.", "Kushika kwa mikono miwili na mguu mmoja au miguu miwili na mkono mmoja wakati wa kupanda au kushuka.", "الحفاظ دائماً على ثلاث نقاط اتصال (يدان وقدم أو قدمان ويد) عند الصعود أو النزول من المعدة.", "Ijide aka abụọ na ụkwụ otu ma ọ bụ ụkwụ abụọ na aka otu mgbe ị na-arịgo ma ọ bụ na-arịdata.", "Never jump off a cab or track; slips and falls are the #1 cause of daily operator injuries."),
                ],
            },
            {
                "slug": "heavy-earth-moving-operator-skills-t2",
                "tier": ("tier_2")[:20],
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
                "required_tools": "Pre-Yard Joystick Simulator Console, Rotary Grade Laser & Mast Receiver, Two-Way Spotter VHF Radio, Heavy-Duty Wheel Chocks, Swing-Radius Barricade Cones.",
                "tool_mastery_guide": (
                    "1. PRE-YARD JOYSTICK SIMULATOR CONSOLE: Switch between ISO and SAE control patterns, practice smooth simultaneous boom/stick/bucket feathering, and score zero collision penalties before live machine seat time.\n"
                    "2. ROTARY GRADE LASER & MAST RECEIVER: Level tripod over benchmark, zero receiver sensor on grade rod/blade mast, and read high/on-grade/low LED/audible cues for motor-grader finishing.\n"
                    "3. TWO-WAY SPOTTER VHF RADIO & HAND SIGNALS: Conduct pre-shift radio channel check; establish immediate 'ALL STOP' emergency word and standard crane/earthmoving hand signals.\n"
                    "4. WHEEL CHOCKS & SWING-RADIUS BARRICADE CONES: Chock front/rear tyres on parked wheeled plant and perimeter-mark the full 360-degree counterweight + bucket reach zone."
                ),
                "safety_guidelines": "STAGE 2 NATIVE SAFETY STANDARD: 1) Never swing a loaded excavator bucket over a haul-truck cab or ground personnel. 2) Travel with loader buckets low (30–40 cm above ground) and move straight up/down steep grades—never diagonally. 3) Engage articulation lock bar before servicing articulated dump trucks or wheel loaders.",
                "field_tips_summary": "Position haul trucks at a 30–45 degree angle to the excavator bench to minimize swing arc and boost cycle productivity.",
                "course_glossary_overview": "Stage 2 Native Glossary: Swing Radius Exclusion Zone, Articulation Lock Bar, and Trench Benching & Spoil Setback.",
                "svg": "vocational/diagrams/heavy_earth_moving_site_safety.svg",
                "modules": [
                    (4, "Module 4 (48h): Excavator Operations — Trenching, Truck Loading & Swing Safety", "ISO/SAE control patterns, trenching, attachments, slope stability, and swing-radius exclusion."),
                    (5, "Module 5 (48h): Dozers & Motor Graders — Pushing, Ripping & Rotary Laser Grade Control", "Slot dozing, ripping hardpan, moldboard angle/pitch, and rotary grade laser finishing."),
                    (6, "Module 6 (48h): Wheel Loaders, Backhoes & Articulated Haul Trucks", "V-pattern stockpile loading, load-carry stability, and rigid/articulated dump truck haulage."),
                    (7, "Module 7 (48h): Compaction Rollers & Site Levelling Works", "Smooth-drum, padfoot, and pneumatic rollers, compaction patterns, and laser grade checks."),
                ],
                "glossary": [
                    ("Swing Radius Exclusion Zone", "360-Degree Counterweight & Boom Barricade", "Barricaded perimeter around an excavator's maximum tail-swing and boom reach where no foot traffic is permitted while live.", "Périmètre balisé autour du rayon maximal de rotation de la tourelle et de la flèche.", "Perímetro delimitado alrededor del radio máximo de giro del contrapeso y la pluma.", "Perímetro delimitado em torno do raio máximo de rotação do contrapeso e da lança.", "Eneo lililozungushiwa uzio kuzunguka mzunguko wa juu wa mkono wa excavator.", "نطاق محظور ومسيّج حول أقصى نصف قطر لدوران ذراع الحفارة والثقل الموازن.", "Oke a gbachiri agbachi gburugburu ebe ogwe excavator na-atụgharị.", "Tail-swing crushing is a leading cause of fatal excavator yard accidents."),
                    ("Articulation Lock Bar", "Center-Hinge Mechanical Crush-Zone Lock", "Heavy steel safety bar pinned across the center pivot frame of articulated loaders and dump trucks before inspection or transport.", "Barre de sécurité verrouillant l'articulation centrale des chargeuses et tombereaux articulés.", "Barra de seguridad que bloquea la articulación central de cargadoras y dúmperes articulados.", "Barra de segurança que bloqueia a articulação central de carregadoras e camiões articulados.", "Chuma cha usalama kinachofunga kiungo cha katikati cha loader au lori linalopinda.", "قضيب أمان فولاذي يثبت المفصل المركزي للوادر والشاحنات المفصلية لمنع الانسحاق.", "Igwe nchekwa nke na-akpọchi nkwonkwo etiti nke loader na gwongworo.", "Prevents fatal crushing in the center pinch zone if steering hydraulics drift."),
                    ("Trench Benching & Spoil Setback", "Excavation Wall Collapse Prevention", "Stepping trench walls and placing excavated spoil piles at least 1.0–1.5m back from the trench edge to prevent cave-ins.", "Aménagement en gradins des parois de tranchée et retrait des déblais pour éviter les éboulements.", "Escalonamiento de paredes de zanja y retiro del material excavado para evitar derrumbes.", "Escalonamento das paredes da vala e afastamento do material escavado para evitar desabamentos.", "Kuchimba kuta za mtaro kwa ngazi na kuweka udongo mbali na ukingo ili kuzuia kubomoka.", "تدرج جدران الخندق وإبعاد ناتج الحفر عن الحافة لمنع الانهيار.", "Ịkpụ mgbidi olulu n'ọkwa na idowe ájá e gwupụtara n'ebe dị anya ka ọ ghara idakwasị.", "Protects both ground workers and the excavator's own tracks from edge failure."),
                ],
            },
            {
                "slug": "heavy-earth-moving-hydraulics-mastery-t3",
                "tier": ("tier_3")[:20],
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
                "required_tools": "600-Bar Hydraulic Pressure Test Gauge Kit, Inline Hydraulic Flow & Temperature Meter, CAN / J1939 Diagnostic Scanner, Ultrasonic Undercarriage Wear Gauge, SOS Oil Sampling Vacuum Pump.",
                "tool_mastery_guide": (
                    "1. 600-BAR HYDRAULIC PRESSURE TEST GAUGE KIT: Connect quick-coupler test hoses ONLY after 0-bar depressurization; start engine, bring oil to 55°C, and measure standby, load-sense delta-P, and main relief pressure.\n"
                    "2. INLINE HYDRAULIC FLOW & TEMPERATURE METER: Plumb in series with pump discharge or case-drain line; gradually load restrictor valve while watching pressure/temperature limits to isolate worn piston pumps.\n"
                    "3. CAN / J1939 DIAGNOSTIC SCANNER: Connect 9-pin Deutsch diagnostic port, read active/logged ECU/MCV fault codes, and command proportional solenoid PWM current sweeps.\n"
                    "4. ULTRASONIC UNDERCARRIAGE WEAR GAUGE & SOS OIL SAMPLING: Measure link rail height, bushing OD, and roller flange wear; draw mid-stream warm hydraulic/engine oil into clean sample bottles without cross-contamination."
                ),
                "safety_guidelines": "STAGE 3–4 NATIVE SAFETY STANDARD: 1) STORED HYDRAULIC ENERGY GATE: Lower all attachments to the ground, shut off engine, cycle pilot levers with key ON to bleed accumulators, and verify 0 bar before opening any fitting. 2) PINHOLE INJECTION RULE: Never check high-pressure hoses for leaks with bare or gloved hands—use cardboard/wood only. 3) Never open a hot pressurized radiator cap.",
                "field_tips_summary": "Over 75% of mobile hydraulic failures trace back to particle or water contamination—always cap open ports immediately and sample oil at every 250-hour interval.",
                "course_glossary_overview": "Stages 3–4 Native Glossary: Zero-Bar Hydraulic Depressurization, Pinhole Fluid Injection Hazard, and Case-Drain Flow.",
                "svg": "vocational/diagrams/mobile_hydraulics_diagnostics.svg",
                "modules": [
                    (8, "Module 8 (48h): Mobile Hydraulics — Pumps, Valves, 600-Bar Testing & Stored Energy", "Gear/vane/piston pumps, directional/relief valves, contamination control, and MEM27017 fault-finding."),
                    (9, "Module 9 (48h): Heavy Diesel Engine, Common-Rail Fuel & Cooling Systems", "Charge-air coolers, fuel water separators, overheating root-cause isolation, and exhaust aftertreatment."),
                    (10, "Module 10 (48h): Electro-Hydraulics, J1939 Scanner & Ultrasonic Undercarriage Wear", "Proportional solenoid testing, CAN diagnostics, and ultrasonic track link/roller wear measurement."),
                    (11, "Module 11 (48h): Scheduled Fleet Preventive Maintenance & SOS Oil Sampling", "250/500/1000/2000-hour PM intervals, lubrication charts, SOS oil analysis, and downtime cost control."),
                    (12, "Module 12 (48h): Role Pathway Capstone & QR Credential Assessment", "Practical site exam & portfolio across Operator, Hydraulic/Repair Technician, Maintenance Tech, or Safety Crew."),
                ],
                "glossary": [
                    ("Zero-Bar Hydraulic Depressurization", "Mandatory Pre-Service Stored Energy Bleed", "Sequence of grounding implements, stopping engine, cycling pilot joysticks with key ON, and confirming 0 bar on a test gauge before loosening fittings.", "Séquence de mise à zéro de la pression hydraulique avant toute intervention sur un raccord.", "Secuencia de despresurización a 0 bar antes de aflojar cualquier racor hidráulico.", "Sequência de despressurização a 0 bar antes de desapertar qualquer ligação hidráulica.", "Utaratibu wa kutoa shinikizo lote la mafuta hadi 0 bar kabla ya kufungua bomba.", "تسلسل تفريغ الطاقة الهيدروليكية المخزنة إلى 0 بار قبل فك أي وصلة.", "Usoro iwepụ nrụgide mmanụ ruo 0 bar tupu imeghe njikọ hydraulic ọ bụla.", "Trapped accumulator oil at 350 bar can eject fittings like projectiles."),
                    ("Pinhole Fluid Injection Hazard", "High-Pressure Skin Penetration Injury", "Medical emergency caused when a microscopic 350+ bar hydraulic leak penetrates skin; requires cardboard leak detection and immediate surgical care.", "Blessure grave par injection sous-cutanée d'huile hydraulique à haute pression.", "Lesión grave por inyección subcutánea de fluido hidráulico a alta presión.", "Lesão grave por injeção subcutânea de fluido hidráulico a alta pressão.", "Jeraha hatari la mafuta ya shinikizo la juu kupenya kwenye ngozi.", "إصابة خطيرة ناجمة عن اختراق رذاذ الزيت الهيدروليكي عالي الضغط للجلد.", "Mmerụ ahụ dị egwu mgbe mmanụ hydraulic dị elu banyere n'ime akpụkpọ ahụ.", "Always pass a piece of cardboard—never your hand—along suspect hoses."),
                    ("Case-Drain Flow", "Internal Hydraulic Pump/Motor Leakage Return", "Controlled internal bypass oil returning from a variable-displacement piston pump or travel motor housing to the tank; rising flow indicates internal wear.", "Débit de fuite interne d'une pompe à pistons retournant au réservoir ; une augmentation signale une usure interne.", "Flujo de fuga interna de una bomba de pistones que regresa al tanque; su aumento indica desgaste interno.", "Fluxo de drenagem interna de uma bomba de pistões de volta ao tanque; o aumento indica desgaste interno.", "Mtiririko wa ndani wa mafuta kutoka kwenye pampu ya pistoni kurudi kwenye tangi unaoonyesha uchakavu.", "تدفق التسريب الداخلي من مضخة المكبس إلى الخزان؛ وزيادته تدل على تآكل داخلي.", "Mmanụ na-esi n'ime mgbapụta piston alaghachi na tankị; ịba ụba ya na-egosi nbibi n'ime.", "Measured with a flow meter during Module 8 diagnostics before condemn-replacing expensive piston pumps."),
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
                    "tier": (spec["tier"])[:20],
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

            for g_idx, g_tuple in enumerate(spec["glossary"], start=1):
                if len(g_tuple) == 11:
                    term, exp, grp, d_en, d_fr, d_es, d_pt, d_sw, d_ar, d_ig, f_app = g_tuple
                else:
                    term, exp, d_en, d_fr, d_es, d_pt, d_sw, d_ar, d_ig, f_app = g_tuple
                    grp = "safety"
                TradeGlossaryTerm.objects.update_or_create(
                    course=course,
                    term=term[:80],
                    defaults={
                        "category": cat,
                        "topic_group": grp,
                        "full_expansion": exp,
                        "definition": d_en,
                        "definition_fr": d_fr,
                        "definition_es": d_es,
                        "definition_pt": d_pt,
                        "definition_sw": d_sw,
                        "definition_ar": d_ar,
                        "definition_ig": d_ig,
                        "field_application": f_app,
                        "available_from_tier_1": True,
                        "order": g_idx,
                    },
                )

            for mod_order, mod_title, mod_summary in spec["modules"]:
                mod, _ = TradeModule.objects.update_or_create(
                    trade_course=course,
                    order=mod_order,
                    defaults={
                        "title": mod_title,
                        "tier": (spec["tier"])[:20],
                        "summary": mod_summary,
                    },
                )
                lesson, _ = TradeLesson.objects.update_or_create(
                    module=mod,
                    order=1,
                    defaults={
                        "title": f"{mod_title} — Stage-Native Safety, Tool Usage & 10-Step Standard",
                        "is_free_preview": spec["is_free_tier"] and mod_order == 1,
                        "estimated_minutes": 45,
                        "learning_objectives": f"1. Execute {mod_title} to NCCER, Skilled Trades Ontario, and Australian MEM standards.\n2. Enforce stage-native site, rollover, and 0-bar hydraulic safety gates.\n3. Master every native tool/gauge in this stage and the 7-language glossary.",
                        "why_it_matters": "Heavy earth-moving equipment carries high capital value and extreme stored mechanical/hydraulic energy; disciplined safety gates, native tool mastery, and 360-degree inspections prevent fatal accidents.",
                        "core_explanation": f"NATIVE TOOL USAGE PROTOCOL:\n{spec['tool_mastery_guide']}",
                        "step_by_step_field_guide": (
                            "1. STAGE-NATIVE SAFETY GATE — PPE & EXCLUSION ZONE: Don Class 3 high-vis vest, hard hat, steel-toe boots, and ear protection; verify >= 3.0m overhead line clearance and swing-radius barricades.\n"
                            "2. STAGE-NATIVE SAFETY GATE — LOTO & ARTICULATION LOCK: Apply LOTO padlock before maintenance and pin the center articulation lock bar on wheeled loaders/ADTs.\n"
                            "3. NATIVE TOOL CALIBRATION & SETUP: Zero track/tyre gauges, rotary grade laser, 600-bar test gauges, or J1939 diagnostic scanner before taking readings.\n"
                            "4. 360-DEGREE GROUND WALK-AROUND: Inspect undercarriage track pitch/rollers or OTR tyre tread/sidewalls, lug nuts, and structural boom welds.\n"
                            "5. HYDRAULIC CYLINDER & HOSE AUDIT: Check chrome rods for pitting, cylinder wipers for weeping, and hose routings for chafing (never touch pressurized hoses).\n"
                            "6. FLUID COMPARTMENTS & FILTERS: Verify engine oil, hydraulic sight-glass level, coolant level (cold only), and drain fuel-water separator.\n"
                            "7. CAB ROPS/FOPS & THREE-POINT MOUNTING: Inspect ROPS bolts and seatbelt webbing; climb using Three-Point Contact and fasten seatbelt before crank.\n"
                            "8. STORED HYDRAULIC DEPRESSURIZATION (SERVICE GATE): Lower all attachments to ground, shut engine off, cycle pilot joysticks with key ON, and confirm 0 bar before opening any fitting.\n"
                            "9. CONTROLLED OPERATION / DIAGNOSTIC RUN: Execute yard task or 600-bar/J1939 measurement while maintaining continuous spotter visual contact.\n"
                            "10. POST-OPERATION COOL-DOWN & DEFECT SIGN-OFF: Park on level ground, lower implements, run 3-minute turbo cool-down, lock hydraulic pilot lever, and sign defect logbook."
                        ),
                        "reference_table": {
                            "caption": "Heavy Earth-Moving Role Pathways & Required Modules",
                            "headers": ["Role Pathway", "Required 48h Modules", "Primary Site Responsibility", "Stage-Native Safety Gate Focus"],
                            "rows": [
                                ["Heavy Plant Operator", "Modules 1–7, 11, 12", "Safe excavation, grading, loading & compaction", "Overhead approach limits, swing zone & slope travel"],
                                ["Hydraulic & Repair Technician", "Modules 1–3, 8–10, 12", "Pump/valve fault-finding, diesel & J1939 repairs", "0-bar depressurization & pinhole leak prevention"],
                                ["Fleet Maintenance Technician", "Modules 1–3, 8–11", "250–2000h PM intervals, oil sampling & wear logs", "LOTO isolation, articulation lock & hot-coolant safety"],
                                ["Site Safety Supervisor / Crew", "Modules 1–3 + Rescue Drills", "Approach limits, spotter control & emergency rescue", "360-degree exclusion enforcement & rollover rescue"],
                            ],
                        },
                        "safety_and_traps": spec["safety_guidelines"],
                        "diagram_or_visual_guide": "Refer to technical schematic below.",
                        "visual_asset_path": spec["svg"],
                        "visual_caption": f"{mod_title} — Safety Exclusion Zones & Diagnostic Standard.",
                        "real_life_scenario": "During a road-grading project, an operator notices sluggish boom lift and milky hydraulic fluid in the sight glass during the Module 3 walk-around check. Logging the defect immediately prevents pump cavitation failure and saves $14,000 in main piston pump replacement.",
                        "practice_activity": "Execute the Native Tool Usage drill, 10-step walk-around & safety checklist, and Stage Glossary checkpoint.",
                        "checkpoint_questions": "1) How do you safely operate the native diagnostic/inspection tools for this stage? 2) What sequence is mandatory before opening any hydraulic fitting?",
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
                    title=f"Heavy Plant Safety, Tools & Field Checkpoint: {mod_title}",
                    tier=spec["tier"],
                    trade_course=course,
                    trade_module=mod,
                    lesson=lesson,
                    defaults={
                        "instructions": "Answer all site safety, native tool usage, and mobile hydraulics scenarios (75% pass threshold).",
                        "quiz_type": ("final_exam" if mod_order == 12 else "module_test")[:20],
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

        safety_org = _get_or_create_safety_partner(
            "Federal Ministry of Works / COREN Heavy Plant & Occupational Safety Standard",
            org_type="regulator",
        )
        valid_fields = {
            f.name
            for f in RoadmapCourse._meta.get_fields()
            if getattr(f, "concrete", False) and not f.many_to_many
        }
        raw_defaults = {
            "title": "Heavy Earth-Moving Equipment: Operations, Mobile Hydraulics & Fleet Maintenance (12 Modules)",
            "pillar": "heavy_plant",
            "sub_category": "Construction, Mining, Mobile Hydraulics & Heavy Plant",
            "trade_outcome": "Certified Heavy Plant Operator, Mobile Hydraulic & Repair Technician, Fleet Preventive Maintenance Technician, or Site Safety Supervisor",
            "search_synonyms": "excavator, bulldozer, motor grader, wheel loader, articulated dump truck, mobile hydraulics, NCCER, Skilled Trades Ontario, MEM27017, heavy plant",
            "tier_scope": ("Tier 1 Free (Modules 1–3) + Tier 2 Operator Yard Skills (Modules 4–7) + Tier 3 H")[:80],
            "duration_hours": 576,
            "is_free_tier": True,
            "is_low_data_friendly": True,
            "startup_tool_cost": ("$450 PPE, Track/Tyre Gauge & Walk-Around Inspection Kit (Tier 1); $3,200 600-Bar Hydraulic & J1939 Diagnostic Kit (Tier 3)")[:20],
            "startup_capital_estimate": "$4,500 Mobile Hydraulic Hose & Field Service Van Starter Kit",
            "languages_available": ["en", "fr", "es", "pt", "sw", "ar", "ig"],
            "collection_tags": ["heavy-plant", "earth-moving", "hydraulics", "construction", "mining"],
            "development_status": ("live")[:20],
            "sponsorship_budget_ngn": 68000000,
            "sponsorship_budget_usd": 45000,
            "sponsorship_deliverables": "12 x 48-hour modular training across 4 role pathways, stage-native safety standards, 7-language native glossaries, and full hands-on tool usage mastery (track/tyre gauges, rotary grade lasers, 600-bar hydraulic test kits, J1939 scanners).",
            "oem_manual_reference": "Modelled on NCCER Heavy Equipment Operations, Skilled Trades Ontario Heavy Equipment Operator/Technician standards, and Australian MEM27017 Mobile Plant Hydraulics fault-finding benchmarks.",
            "safety_framework_summary": "STAGE-NATIVE SAFETY STANDARD IN ALL 12 MODULES: >= 3.0m overhead power-line approach clearance (up to 50kV) with dedicated spotter, >= 1.5x trench-depth setback, ROPS/FOPS seatbelt lock, Three-Point Contact, and zero-bar hydraulic accumulator depressurization before opening fittings.",
            "requires_regulator_signoff": True,
            "safety_endorsed_by": safety_org,
            "linked_trade_course": created_courses["tier_1"],
            "summary": "12 x 48-hour modules (576h total) spanning site safety, 360-degree walk-around inspections, excavator/dozer/grader/loader/roller operations, 600-bar mobile hydraulics diagnostics, J1939 electro-hydraulics, and 250–2000h fleet preventive maintenance.",
        }
        RoadmapCourse.objects.update_or_create(
            slug="heavy-earth-moving-equipment-operations-hydraulics",
            defaults={k: v for k, v in raw_defaults.items() if k in valid_fields},
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Seeded Heavy Earth-Moving Equipment ({len(created_courses)} tiers covering all 12 modules) with native safety standards, 7-language glossaries, tool usage mastery, and enriched RoadmapCourse."
            )
        )
