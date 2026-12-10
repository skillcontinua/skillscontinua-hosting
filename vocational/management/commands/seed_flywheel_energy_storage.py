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
        "sector": "Clean Energy & Industrial Safety",
        "country": "Nigeria",
        "is_verified": True,
        "description": f"Safety and regulatory benchmark authority: {name}.",
    }
    obj, _ = PartnerOrganization.objects.get_or_create(
        name=name,
        defaults={k: v for k, v in defaults.items() if k in valid},
    )
    return obj


class Command(BaseCommand):
    help = "Seed all 5 Flywheel Energy Storage courses with course-native safety standards, 7-language glossaries, and native tool usage mastery."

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
                "description": "Five 48-hour courses with course-native kinetic/electrical safety standards, 7-language native glossaries, and full tool usage mastery.",
                "logo_svg_or_icon": "bi-arrow-repeat",
            },
        )

        courses_spec = [
            {
                "slug": "flywheel-energy-storage-basics-t1",
                "tier": ("tier_1")[:20],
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
                "description": "Understand why storage matters for African power systems, why a flywheel stores rather than generates electricity (E = 1/2 I w^2), kinetic safety boundaries, and when a flywheel outperforms batteries.",
                "credential_awarded": "Tier 1 Readiness Record — Energy Storage & Flywheel Safety Fundamentals",
                "required_tools": "CAT III Digital Multimeter, Non-Contact Optical Tachometer, Digital Stopwatch, ANSI Z87.1 Safety Glasses, Battery-vs-Flywheel LCOS Comparison Worksheet.",
                "tool_mastery_guide": (
                    "1. CAT III DIGITAL MULTIMETER: Inspect probe insulation before use; select DC Volts (600V range) to verify zero residual voltage across motor-generator terminals before touching leads.\n"
                    "2. NON-CONTACT OPTICAL TACHOMETER: Apply a single strip of reflective tape to the low-speed demo wheel rim; hold laser beam perpendicular at 15–30 cm behind the safety guard—never reach past the guard.\n"
                    "3. DIGITAL STOPWATCH (SPIN-DOWN DECAY TIMING): Start timer at exact power cut-off RPM and log 10-second RPM intervals to plot bearing/air-drag coast-down curve.\n"
                    "4. LCOS COMPARISON WORKSHEET: Input cycle count, ambient temperature derating, and replacement intervals to compare flywheel vs. LiFePO4 and lead-acid cost per delivered kWh."
                ),
                "safety_guidelines": "COURSE 1 NATIVE SAFETY STANDARD: 1) A flywheel does NOT generate electricity; it stores rotational kinetic energy (E = 1/2 I w^2). 2) Never touch any rotating shaft or open a sealed vacuum rotor housing. 3) Verify complete 0-RPM spin-down and <50V DC terminal reading before touching lab rigs.",
                "field_tips_summary": "Compare storage on Levelized Cost of Storage (LCOS per kWh-cycle) over full lifetime cycles—not upfront sticker price alone.",
                "course_glossary_overview": "Course 1 Native Glossary: Kinetic Rotational Energy (E = 1/2 I w^2), Depth of Discharge (DoD), and Sealed Vacuum Containment.",
                "svg": "vocational/diagrams/flywheel_architecture_sealed_rotor.svg",
                "modules": [
                    (1, "Module 1: Why Storage Matters, Rotational Physics (E = 1/2 I w^2) & Kinetic Safety", "Grid gaps, diesel dependence, rotational kinetic energy math, and Course 1 kinetic containment safety."),
                    (2, "Module 2: Storage Technologies, Native Tool Usage & African Microgrid Case Studies", "Comparing batteries vs. flywheels (Marsabit Kenya) plus optical tachometer and multimeter measurement labs."),
                ],
                "glossary": [
                    ("Kinetic Rotational Energy", "E = 1/2 I w^2", "theory", "Mechanical energy stored in a spinning mass, proportional to moment of inertia (I) and angular velocity squared (w^2).", "Énergie mécanique stockée dans une masse en rotation (E = 1/2 I w^2).", "Energía mecánica almacenada en una masa giratoria (E = 1/2 I w^2).", "Energia mecânica armazenada numa massa em rotação (E = 1/2 I w^2).", "Nishati ya mwendo iliyohifadhiwa kwenye gurudumu linalozunguka.", "الطاقة الميكانيكية المخزنة في كتلة دوارة.", "Ike mmegharị echekwara n'ime wiil na-agbagharị.", "Doubling rotor RPM quadruples stored kinetic energy—and quadruples containment safety requirements."),
                    ("Depth of Discharge (DoD)", "Usable Energy Cycling Range (%)", "theory", "Percentage of total rated storage capacity discharged in a single cycle without damaging the unit.", "Pourcentage de capacité totale déchargée par cycle sans endommager le système.", "Porcentaje de capacidad total descargada por ciclo sin dañar el sistema.", "Percentagem de capacidade total descarregada por ciclo sem danificar o sistema.", "Asilimia ya uwezo wa hifadhi unaotumika katika mzunguko mmoja.", "نسبة السعة الإجمالية المفرغة في دورة واحدة دون إتلاف الوحدة.", "Pasentị nke ike echekwara a na-eji n'otu okirikiri.", "Flywheels cycle repeatedly across deep DoD without chemical degradation."),
                    ("Sealed Vacuum Containment", "OEM Zero-Access Rotor Enclosure", "safety", "Evacuated protective housing that eliminates aerodynamic drag and contains rotor energy; strictly closed to non-OEM personnel.", "Enceinte sous vide étanche réduisant la traînée et confinant l'énergie du rotor ; accès interdit hors OEM.", "Recinto sellado al vacío que reduce la fricción aerodinámica y contiene el rotor; prohibido abrirlo sin autorización OEM.", "Invólucro selado a vácuo que reduz o arrasto aerodinâmico e contém o rotor; abertura proibida sem autorização OEM.", "Kasha la utupu lililofungwa linalopunguza msuguano wa hewa na kulinda usalama.", "غلاف مفرغ ومغلق بإحكام يقلل مقاومة الهواء ويحتوي طاقة الدوار؛ يُحظر فتحه لغير الشركة المصنعة.", "Igbe ikuku mechiri emechi nke na-egbochi ikuku na-ebelata ọsọ ma na-echebe rotor.", "Never break vacuum seals or unbolt containment flanges in the field."),
                ],
            },
            {
                "slug": "flywheel-technician-oem-commissioning-t2",
                "tier": ("tier_2")[:20],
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
                "description": "Install, commission, maintain, and fault-find flywheel energy storage units to OEM procedures while strictly enforcing LOTO and the sealed-rotor safety boundary.",
                "credential_awarded": "Tier 2 Practitioner Credential — Certified Flywheel Field Technician",
                "required_tools": "LOTO Padlock & Hasps, Tri-Axial Vibration Meter, Infrared Thermal Camera, Digital Vacuum Pressure Gauge, 1000V Insulated Torque Wrench, Insulation Resistance Tester (Megohmmeter).",
                "tool_mastery_guide": (
                    "1. TRI-AXIAL VIBRATION METER: Mount magnetic accelerometer cleanly on OEM bearing-housing test pads (horizontal, vertical, axial) and record velocity (mm/s RMS) at rated speed.\n"
                    "2. INFRARED THERMAL CAMERA: Set emissivity to 0.95 for painted housings/busbars; scan inverter IGBTs, DC bus connections, and cooling heat exchangers under full load.\n"
                    "3. DIGITAL VACUUM GAUGE: Read chamber mbar/Pa pressure via external telemetry port without breaking vacuum isolation valves; verify pump-down recovery time.\n"
                    "4. 1000V INSULATED TORQUE WRENCH & MEGOHMMETER: After LOTO + 0-RPM confirmation, test phase-to-ground insulation (500V/1000V DC) and torque busbar lugs to exact OEM Nm spec."
                ),
                "safety_guidelines": "COURSE 2 NATIVE SAFETY STANDARD: 1) STRICT OEM BOUNDARY: Technicians NEVER open the sealed rotor chamber. 2) Execute full electrical LOTO + verify 0-RPM spin-down and DC bus discharge (<50V) before touching busbars. 3) Trigger immediate controlled spin-down on vacuum loss or >25% vibration spike.",
                "field_tips_summary": "Baseline vibration and bearing temperature logs during initial spin-up commissioning are the single best early-warning diagnostic tool.",
                "course_glossary_overview": "Course 2 Native Glossary: LOTO Spin-Down Verification, Vibration Spectrum Baseline, and OEM Warranty Boundary.",
                "svg": "vocational/diagrams/flywheel_architecture_sealed_rotor.svg",
                "modules": [
                    (1, "Module 1: High-Speed Rotor Hazards, LOTO & Safe Site Installation", "Containment rules, seismic/anchor foundations, cooling/ventilation loops, and LOTO-verified DC/AC busbar wiring."),
                    (2, "Module 2: Commissioning, Diagnostic Tool Mastery & Fault Decision Trees", "Vibration meter, thermal camera, vacuum gauge & megohmmeter workflows plus OEM escalation."),
                ],
                "glossary": [
                    ("LOTO Spin-Down Verification", "Lockout/Tagout + Zero-RPM Confirmation", "Mandatory safety procedure combining electrical breaker lockout, DC bus voltage verification (< 50V), and controller confirmation that rotor speed is 0 RPM.", "Procédure obligatoire combinant consignation électrique, vérification bus DC (< 50V) et confirmation d'arrêt complet (0 tr/min).", "Procedimiento obligatorio de bloqueo eléctrico, verificación de bus CC (< 50V) y confirmación de 0 RPM.", "Procedimento obrigatório de bloqueio elétrico, verificação de barramento CC (< 50V) e confirmação de 0 RPM.", "Utaratibu wa lazima wa kufunga umeme na kuthibitisha kasi ya mzunguko imefika 0 RPM.", "إجراء إغلاق وتأمين كهربائي إلزامي مع التحقق من توقف الدوار تماماً عند 0 دورة في الدقيقة.", "Usoro mkpọchi ọkụ eletrik na nkwenye na wiil akwụsịla kpamkpam na 0 RPM.", "A spinning rotor acts as a live generator even after grid power is disconnected; always confirm 0 RPM."),
                    ("Vibration Spectrum Baseline", "Commissioning Mechanical Health Signature", "Initial accelerometer readings recorded at rated RPM during commissioning to detect bearing wear or foundation loosening early.", "Relevés vibratoires initiaux enregistrés à vitesse nominale lors de la mise en service.", "Lecturas iniciales de vibración registradas a RPM nominales durante la puesta en marcha.", "Leituras iniciais de vibração registadas à rotação nominal durante o comissionamento.", "Vipimo vya awali vya mtetemo vinavyorekodiwa wakati wa uwashaji wa kwanza.", "قراءات الاهتزاز الأولية المسجلة عند السرعة الاسمية أثناء التشغيل الأولي.", "Ndekọ mbụ nke mkpatụ e dekọrọ mgbe a na-amalite igwe.", "Any > 25% rise above commissioning vibration baseline triggers immediate controlled spin-down."),
                    ("OEM Warranty Boundary", "External-Only Field Service Scope", "Contractual and safety perimeter restricting field technicians to external power electronics, cooling, vacuum pumps, and sensors.", "Périmètre contractuel et de sécurité limitant les techniciens de terrain aux composants externes.", "Perímetro contractual y de seguridad que limita a los técnicos de campo a componentes externos.", "Perímetro contratual e de segurança que limita os técnicos de campo aos componentes externos.", "Mpaka wa usalama unaowazuia mafundi wa shambani kufungua chumba cha ndani cha rotor.", "نطاق الخدمة الميدانية الذي يقصر عمل الفنيين على الأنظمة الخارجية ويحظر فتح غرفة الدوار.", "Oke ọrụ nchekwa nke na-egbochi ndị ọrụ imeghe igbe rotor dị n'ime.", "Opening sealed rotor bolts voids OEM warranty and creates a severe mechanical hazard."),
                ],
            },
            {
                "slug": "solar-flywheel-microgrid-design-t3",
                "tier": ("tier_3")[:20],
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
                "required_tools": "8760-Hour Load & Solar Irradiance Spreadsheet Model, HOMER-Compatible Hybrid Sizing Tool, Single-Line Protection CAD Template, Power Quality Analyzer Dataset.",
                "tool_mastery_guide": (
                    "1. 8760-HOUR LOAD & IRRADIANCE SPREADSHEET: Import 1-minute or hourly site load profiles, separate peak motor-inrush kW from base energy kWh, and model cloud-transient ramps.\n"
                    "2. HOMER-COMPATIBLE HYBRID SIZING TOOL: Configure flywheel kW/kWh dispatch thresholds to shave peaks and absorb rapid swings while keeping battery discharge <= C/5.\n"
                    "3. SINGLE-LINE PROTECTION CAD TEMPLATE: Place DC/AC breakers, anti-islanding relays, surge arresters, and emergency E-Stop spin-down interlocks.\n"
                    "4. POWER QUALITY ANALYZER DATASET: Verify THD (< 5%), voltage dip ride-through, and frequency nadir compliance (±0.5 Hz) during simulated step loads."
                ),
                "safety_guidelines": "COURSE 3 NATIVE SAFETY STANDARD: 1) Every hybrid single-line diagram must include anti-islanding protection, DC/AC arc-flash isolation, and emergency E-Stop spin-down interlocks. 2) Verify short-circuit fault current contribution from flywheel inverters before sizing switchgear.",
                "field_tips_summary": "Size the flywheel for peak power (kW) and fast cloud/motor transients, and size the battery bank for steady overnight energy (kWh).",
                "course_glossary_overview": "Course 3 Native Glossary: Synthetic Inertia, Anti-Islanding Protection, and Power-vs-Energy Decoupling.",
                "svg": "vocational/diagrams/solar_flywheel_hybrid_microgrid.svg",
                "modules": [
                    (1, "Module 1: Load Surveys, Resource Assessment & Hybrid Protection Safety", "PV/wind variability, AC/DC coupling, grid-forming inverters, synthetic inertia, and anti-islanding safety."),
                    (2, "Module 2: Hybrid Sizing Software Mastery & Clinic/Telecom Capstone", "Sizing flywheel kW vs. battery kWh using 8760-hour simulation tools and Marsabit benchmark defense."),
                ],
                "glossary": [
                    ("Synthetic Inertia", "Fast Sub-Second Frequency Stabilization", "Rapid active power injection or absorption from a flywheel inverter within milliseconds to arrest frequency drops during cloud transients or motor starts.", "Injection ou absorption rapide de puissance active par un volant d'inertie en quelques millisecondes.", "Inyección o absorción rápida de potencia activa desde un volante de inercia en milisegundos.", "Injeção ou absorção rápida de potência ativa por um volante de inércia em milissegundos.", "Uingizaji wa haraka wa nguvu ya umeme kutoka kwa flywheel ndani ya milisekunde.", "ضخ أو امتصاص سريع للقدرة الفعالة من الحدافة خلال أجزاء من الثانية لتثبيت التردد.", "Ntinye ike ngwa ngwa sitere na flywheel n'ime millisecond iji mee ka ugboro ọkụ kwụsie ike.", "Prevents microgrid brownouts and protects battery banks from high-C-rate stress."),
                    ("Anti-Islanding Protection", "Grid-Loss Disconnection Safety Interlock", "Mandatory protection relay function that isolates distributed generation and flywheel discharge from energizing a dead utility line.", "Fonction de protection isolant le micro-réseau d'une ligne publique hors tension.", "Función de protección que aísla la microrred de una línea pública sin tensión.", "Função de proteção que isola a microrrede de uma linha pública sem tensão.", "Mfumo wa ulinzi unaotenganisha gridi ndogo na waya wa umeme uliokatika.", "وظيفة حماية تفصل الشبكة الصغيرة عن خط المرافق المقطوع لحماية عمال الصيانة.", "Nchedo nke na-ekewapụ microgrid na eriri ọkụ gbanyụrụ agbanyụ.", "Protects utility linemen from back-fed voltage during grid outages."),
                    ("Power-vs-Energy Decoupling", "Hybrid kW / kWh Sizing Architecture", "Engineering method assigning high-power rapid transients (kW) to the flywheel and multi-hour base energy (kWh) to batteries.", "Méthode attribuant les pointes de puissance (kW) au volant et l'énergie longue durée (kWh) aux batteries.", "Método que asigna los picos de potencia (kW) al volante y la energía prolongada (kWh) a las baterías.", "Método que atribui os picos de potência (kW) ao volante e a energia prolongada (kWh) às baterias.", "Mbinu ya kugawa nguvu ya haraka (kW) kwa flywheel na nishati ya muda mrefu (kWh) kwa betri.", "منهجية هندسية تخصص القدرة اللحظية العالية للحدافة والطاقة طويلة الأمد للبطاريات.", "Usoro nke na-ekenye ike ngwa ngwa (kW) na flywheel na ike ogologo oge (kWh) na batrị.", "Cuts battery bank replacement frequency by 2x–3x in hot African climates."),
                ],
            },
            {
                "slug": "flywheel-build-simulator-lab-t3",
                "tier": ("tier_3")[:20],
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
                "description": "Design, balance, and test a low-speed contained bench flywheel model with brushless motor-generator electronics under strict containment and RPM-cap safety protocols.",
                "credential_awarded": "Tier 3 Advanced Credential — Electromechanical Storage Prototyping & Simulation",
                "required_tools": "Contained Low-Speed Bench Rig with Polycarbonate/Steel Shield, Brushless Motor-Generator, Bi-Directional ESC/Inverter Controller, Static/Dynamic Balancing Jig, USB Voltage/Current/RPM Datalogger.",
                "tool_mastery_guide": (
                    "1. STATIC/DYNAMIC BALANCING JIG: Level knife-edge or low-friction bearing rails, mark heavy rotor spot at 6 o'clock, add counterweight opposite, and verify zero drift at 8 clock positions.\n"
                    "2. CONTAINED BENCH RIG & INTERLOCK SHIELD: Lock polycarbonate/steel blast shield and verify lid micro-switch cuts controller enable signal if opened.\n"
                    "3. BI-DIRECTIONAL CONTROLLER & RPM GOVERNOR: Program hard electronic RPM ceiling (< 30% hoop-stress limit), soft-start ramp, and regenerative braking load resistor.\n"
                    "4. USB VOLTAGE/CURRENT/RPM DATALOGGER: Sample at >= 10 Hz during charge spin-up, coast-down decay, and resistive load discharge to compute round-trip efficiency."
                ),
                "safety_guidelines": "COURSE 4 NATIVE SAFETY STANDARD: 1) MANDATORY CONTAINMENT & RPM CAP: Bench rotors operate ONLY inside locked instructor-inspected containment shields and strictly below the electronic RPM governor cap. 2) Dynamic balance check and instructor sign-off required before every energization.",
                "field_tips_summary": "Static and dynamic rotor balancing before spin-up cuts bearing friction losses dramatically and prevents destructive harmonic resonance.",
                "course_glossary_overview": "Course 4 Native Glossary: Dynamic Rotor Balancing, Hoop Stress Burst Limit, and Spin-Down Coasting Decay.",
                "svg": "vocational/diagrams/flywheel_architecture_sealed_rotor.svg",
                "modules": [
                    (1, "Module 1: Rotor Physics, Hoop Stress Safety, Balancing & Containment Engineering", "Mass-radius geometry, steel vs. composite hoop stress limits, balancing jig mastery, and containment design."),
                    (2, "Module 2: Brushless Motor-Generator Bench Build & Solar Charge-Discharge Simulation", "Balanced low-speed spin-up/spin-down logging under RPM-cap interlocks, loss modelling, and lab report."),
                ],
                "glossary": [
                    ("Dynamic Rotor Balancing", "Eliminating Rotational Unbalance Forces", "Precision mass distribution around the spin axis so center of mass aligns with axis of rotation, preventing bearing overload.", "Équilibrage de précision autour de l'axe de rotation pour éviter les vibrations destructrices.", "Equilibrado de precisión alrededor del eje de giro para evitar vibraciones destructivas.", "Equilibragem de precisão em torno do eixo de rotação para evitar vibrações destrutivas.", "Usawazishaji sahihi wa uzito kuzunguka mhimili wa mzunguko ili kuzuia mtetemo.", "موازنة دقيقة للكتلة حول محور الدوران لمنع الاهتزازات وتلف المحامل.", "Nhazi nke ibu gburugburu axis ntụgharị iji gbochie mkpatụ.", "Must be verified statically and dynamically before any powered bench test."),
                    ("Hoop Stress Burst Limit", "Maximum Safe Rim Tensile Stress", "Circumferential mechanical stress (sigma = rho * r^2 * w^2) that limits maximum safe rotor tip speed.", "Contrainte circonférentielle limitant la vitesse périphérique maximale de sécurité du rotor.", "Tensión circunferencial que limita la velocidad periférica máxima segura del rotor.", "Tensão circunferencial que limita a velocidade periférica máxima segura do rotor.", "Msongo wa mvutano unaoweka kikomo cha kasi ya juu ya usalama ya rotor.", "الإجهاد المحيطي الذي يحدد السرعة القصوى الآمنة لحافة الدوار.", "Nchegbu gburugburu nke na-egbochi oke ọsọ nchekwa nke rotor.", "Dictates why bench labs enforce a strict electronic RPM governor cap."),
                    ("Spin-Down Coasting Decay", "Parasitic Drag & Bearing Loss Test", "Measurement of RPM decay over time with power disconnected to quantify bearing friction and windage losses.", "Mesure de la décélération libre pour quantifier les pertes par frottement et traînée.", "Medición de la desaceleración libre para cuantificar pérdidas por fricción y arrastre.", "Medição da desaceleração livre para quantificar perdas por atrito e arrasto.", "Kipimo cha kupungua kwa kasi ya mzunguko baada ya kuzima umeme ili kupima msuguano.", "قياس تباطؤ السرعة بعد فصل الطاقة لتحديد فواقد الاحتكاك ومقاومة الهواء.", "Nlele nke mbelata ọsọ mgbe agbanyụrụ ọkụ iji chọpụta mfu ike.", "A steep drop in coast-down time signals bearing degradation or vacuum loss."),
                ],
            },
            {
                "slug": "flywheel-eaas-business-financing-t2",
                "tier": ("tier_2")[:20],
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
                "description": "Turn flywheel and hybrid solar storage into bankable Energy-as-a-Service enterprises: levelized cost per kWh-cycle, diesel displacement ROI, blended finance, and investor pitch.",
                "credential_awarded": "Tier 2 Practitioner Credential — Clean Energy EaaS Venture & Financing Specialist",
                "required_tools": "Levelized Cost of Storage (LCOS) Cash-Flow Model, Diesel Displacement Audit Calculator, Ring-Fenced HSE & OEM SLA Contract Template, 10-Minute Investor Pitch Deck.",
                "tool_mastery_guide": (
                    "1. LCOS CASH-FLOW MODEL: Build 15-year discounted cash flows comparing flywheel-solar CapEx + OpEx against 2–3 battery bank replacements.\n"
                    "2. DIESEL DISPLACEMENT AUDIT CALCULATOR: Convert generator fuel logs (litres/hour), lube oil changes, and overhaul intervals into net NGN/USD savings per kWh.\n"
                    "3. HSE & OEM SLA CONTRACT TEMPLATE: Embed ring-fenced escrow clauses for OEM preventive maintenance, NEMSA/COREN safety audits, and uptime guarantees.\n"
                    "4. 10-MINUTE INVESTOR PITCH DECK: Structure unit economics, blended DFI/grant/local-bank capital stack, and customer payback milestones."
                ),
                "safety_guidelines": "COURSE 5 NATIVE SAFETY STANDARD: 1) Every commercial EaaS SLA contract must ring-fence budget for OEM-certified preventive maintenance, NEMSA/COREN electrical inspection, and environmental spill/fire compliance. 2) Never cut HSE or OEM warranty reserves to artificially lower tariff quotes.",
                "field_tips_summary": "Target high-cycle commercial loads—telecom towers, health clinics, cold-storage hubs, and factories—where diesel fuel displacement pays back capital fastest.",
                "course_glossary_overview": "Course 5 Native Glossary: Levelized Cost of Storage (LCOS), Energy-as-a-Service (EaaS), and Ring-Fenced HSE & OEM SLA Reserve.",
                "svg": "vocational/diagrams/solar_flywheel_hybrid_microgrid.svg",
                "modules": [
                    (1, "Module 1: African Storage Markets, High-Cycle Segments & LCOS Tool Mastery", "Telecom towers, clinics, mines, factories, LCOS spreadsheet modelling, and diesel displacement ROI."),
                    (2, "Module 2: EaaS Contracts, Ring-Fenced HSE/OEM SLAs, Blended Financing & Pitch", "Leasing/PAYG structures, mandatory safety & OEM maintenance reserves, grants/DFI/carbon finance, and 10-minute pitch."),
                ],
                "glossary": [
                    ("Levelized Cost of Storage (LCOS)", "Lifetime Cost per Delivered kWh-Cycle", "Total discounted capital, installation, and maintenance cost divided by cumulative kWh delivered over the asset's life.", "Coût total actualisé d'un système de stockage divisé par le cumul de kWh délivrés.", "Costo total descontado de un sistema de almacenamiento dividido por los kWh acumulados entregados.", "Custo total descontado de um sistema de armazenamento dividido pelos kWh acumulados entregues.", "Gharama ya jumla ya hifadhi ikigawanywa na jumla ya kWh zilizotolewa katika maisha yake.", "إجمالي التكلفة المخصومة لنظام التخزين مقسوماً على إجمالي الكيلوواط ساعة المسلّمة طوال عمره.", "Mkpokọta ego nchekwa ike kewara site na mkpokọta kWh ọ nyere n'oge ndụ ya.", "Flywheels beat batteries on LCOS in high-cycle daily power stabilization."),
                    ("Energy-as-a-Service (EaaS)", "Zero-CapEx Availability & kWh Tariff Model", "Commercial contract where the provider owns, insures, and maintains the flywheel-solar asset while the client pays per kWh or uptime SLA.", "Contrat commercial où le fournisseur finance et maintient l'équipement contre paiement à l'usage.", "Contrato comercial donde el proveedor financia y mantiene el equipo contra pago por uso.", "Contrato comercial onde o fornecedor financia e mantém o equipamento mediante pagamento por uso.", "Mkataba wa kibiashara ambapo mtoa huduma anamiliki na kutunza mitambo na mteja analipia matumizi.", "نموذج تعاقدي يمتلك فيه المزود نظام التخزين ويشغله مقابل تعريفة خدمة أو توفر الطاقة.", "Nkwekọrịta azụmahịa ebe onye na-enye ọrụ na-elekọta igwe ma onye ahịa na-akwụ ụgwọ maka ike e ji mee ihe.", "Removes upfront CapEx barriers for clinics, factories, and telecom tower operators."),
                    ("Ring-Fenced HSE & OEM SLA Reserve", "Mandatory Safety & Maintenance Escrow", "Dedicated contractual budget allocation guaranteeing OEM-authorized servicing and statutory electrical safety inspections throughout the EaaS term.", "Réserve budgétaire dédiée garantissant la maintenance OEM et les contrôles de sécurité électrique.", "Reserva presupuestaria dedicada que garantiza el mantenimiento OEM y las inspecciones de seguridad.", "Reserva orçamental dedicada que garante a manutenção OEM e as inspeções de segurança.", "Bajeti maalum iliyotengwa kuhakikisha matengenezo ya OEM na ukaguzi wa usalama.", "مخصص مالي محمي في العقد لضمان الصيانة المعتمدة وفحوصات السلامة الكهربائية.", "Ego echekwara n'akwụkwọ nkwekọrịta iji hụ na ndozi OEM na nyocha nchekwa na-aga n'ihu.", "Protects asset uptime, investor returns, and site personnel safety."),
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
                    "tier": (spec["tier"])[:20],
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
                        "title": f"{mod_title} — Course-Native Safety, Tool Usage & 10-Step Standard",
                        "is_free_preview": spec["is_free_tier"] and mod_order == 1,
                        "estimated_minutes": 45,
                        "learning_objectives": f"1. Master {mod_title} within the {spec['pillar_tag']} pillar.\n2. Enforce Course {idx}'s native kinetic/electrical safety standard.\n3. Operate all Course {idx} native instruments/tools accurately and master the 7-language glossary.",
                        "why_it_matters": "Safe, reliable African microgrids require technicians and designers who respect course-specific safety boundaries, master every native measurement/modelling tool, and communicate clearly in 7 languages.",
                        "core_explanation": f"NATIVE TOOL USAGE PROTOCOL:\n{spec['tool_mastery_guide']}",
                        "step_by_step_field_guide": (
                            "1. COURSE-NATIVE SAFETY GATE — PPE & CONTAINMENT: Don ANSI Z87.1 eye protection and insulated footwear; verify the sealed rotor chamber is intact and unbreached.\n"
                            "2. COURSE-NATIVE SAFETY GATE — LOTO & ZERO-RPM: Apply personal LOTO padlock to AC/DC isolators and confirm 0 RPM before inspecting external terminals.\n"
                            "3. COURSE-NATIVE SAFETY GATE — DC BUS CHECK: Measure DC link busbars with a CAT III/IV multimeter to confirm < 50V residual voltage.\n"
                            "4. NATIVE TOOL SETUP & CALIBRATION: Zero/calibrate Course instruments (optical tachometer, vibration meter, thermal camera, or simulation dataset).\n"
                            "5. ENVIRONMENTAL & ANCHOR AUDIT: Inspect foundation anchor bolts, cooling airflow clearance, and ambient temperature (-10°C to +50°C).\n"
                            "6. VACUUM & BEARING TELEMETRY LOG: Record vacuum pressure gauge reading and bearing temperatures against OEM commissioning tolerances.\n"
                            "7. CONTROL & ANTI-ISLANDING INTERLOCK CHECK: Verify emergency E-Stop spin-down circuit and grid anti-islanding relay response.\n"
                            "8. CONTROLLED CHARGE / SIMULATION RUN: Energize inverter in charge mode (or run 8760h/LCOS model) and log voltage, current, and RPM curve.\n"
                            "9. DISCHARGE TRANSIENT / SENSITIVITY TEST: Verify sub-second (< 10 ms) voltage/frequency stabilization or LCOS payback sensitivity.\n"
                            "10. SIGN-OFF & QR PORTFOLIO LOGGING: Export telemetry/worksheets, review Course Glossary terms, and submit for >= 70% QR-verifiable assessment."
                        ),
                        "reference_table": {
                            "caption": "Flywheel vs. Electrochemical Battery Safety & Operational Comparison",
                            "headers": ["Parameter", "Flywheel Energy Storage", "Lithium-Ion (LiFePO4)", "Lead-Acid"],
                            "rows": [
                                ["Cycle Life", "100,000+ full cycles (20+ yrs)", "3,000–6,000 cycles", "500–1,200 cycles"],
                                ["Response Time", "< 10 milliseconds", "50–200 milliseconds", "100–300 milliseconds"],
                                ["Primary Hazard & Control", "Rotational kinetic energy -> OEM sealed containment & LOTO 0-RPM gate", "Thermal runaway -> BMS & fire suppression", "Hydrogen gas & acid -> Ventilation & PPE"],
                                ["Best Microgrid Role", "Peak power, synthetic inertia & transients", "Multi-hour overnight bulk energy", "Low-cost backup only"],
                            ],
                        },
                        "safety_and_traps": spec["safety_guidelines"],
                        "diagram_or_visual_guide": "Refer to technical schematic below.",
                        "visual_asset_path": spec["svg"],
                        "visual_caption": f"{spec['title']} — System Architecture & Safety Boundary.",
                        "real_life_scenario": "At a hybrid wind-solar-diesel microgrid modeled on Marsabit (Kenya), adding a flywheel absorbs second-by-second wind gusts and motor inrush, allowing diesel generators to shut off safely during high-renewable periods.",
                        "practice_activity": "Complete the Native Tool Usage drill, 10-step safety checklist, and Course Glossary checkpoint.",
                        "checkpoint_questions": "1) How do you safely set up and read the native instruments for this course? 2) What safety boundary applies to the sealed rotor chamber?",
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
                                "question": "Which safety gate is mandatory across all 5 Flywheel courses before servicing external power terminals?",
                                "options": [
                                    "Apply LOTO, confirm 0 RPM spin-down, verify DC bus < 50V, and never open the sealed rotor chamber",
                                    "Unbolt the vacuum rotor lid to let heat escape faster",
                                    "Short-circuit the DC bus with a screwdriver",
                                    "Skip vibration logging if the unit sounds quiet",
                                ],
                                "answer_index": 0,
                                "explanation": "LOTO isolation, 0-RPM confirmation, < 50V DC bus check, and keeping the rotor housing sealed are mandatory safety gates.",
                            },
                        ],
                    },
                )

                quiz, _ = Quiz.objects.update_or_create(
                    title=f"Course {idx} Safety, Tools & Technical Checkpoint: {mod_title}",
                    tier=spec["tier"],
                    trade_course=course,
                    trade_module=mod,
                    lesson=lesson,
                    defaults={
                        "instructions": "Pass threshold: 70% overall weighted score (including 100% pass on Course-Native Safety & Tool Usage gates).",
                        "quiz_type": ("final_exam" if mod_order == 2 else "module_test")[:20],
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

        safety_org = _get_or_create_safety_partner(
            "NEMSA / COREN Electrical & Kinetic Containment Safety Review",
            org_type="regulator",
        )
        valid_fields = {
            f.name
            for f in RoadmapCourse._meta.get_fields()
            if getattr(f, "concrete", False) and not f.many_to_many
        }
        raw_defaults = {
            "title": "Flywheel Kinetic Energy Storage, Hybrid Microgrids & EaaS (5-Course Track)",
            "pillar": "clean_energy",
            "sub_category": "Clean Energy, Kinetic Storage & Hybrid Microgrids",
            "trade_outcome": "Certified Flywheel Field Technician, Hybrid Solar-Flywheel Microgrid Designer, and Energy-as-a-Service (EaaS) Venture Operator",
            "search_synonyms": "flywheel energy storage, kinetic battery, synthetic inertia, solar hybrid microgrid, EaaS, Energiestro, ABB, Amber Kinetics, Stornetic, Piller",
            "tier_scope": ("Tier 1 Free (Course 1) + Tier 2 Practitioner (Courses 2 & 5) + Tier 3 Advanced (")[:80],
            "duration_hours": 240,
            "is_free_tier": True,
            "is_low_data_friendly": True,
            "startup_tool_cost": ("$0 for Courses 1 & 5 (Immediate Launch); $18,500 Hub Lab Kit for Courses 2–4")[:20],
            "startup_capital_estimate": "$1,200 EaaS Commercial Audit & Metering Starter Kit",
            "languages_available": ["en", "fr", "es", "pt", "sw", "ar", "ig"],
            "collection_tags": ["clean-energy", "microgrids", "flywheel", "eaas", "umuahia-hub"],
            "development_status": ("live")[:20],
            "sponsorship_budget_ngn": 42500000,
            "sponsorship_budget_usd": 28500,
            "sponsorship_deliverables": "Immediate zero-hardware rollout of Course 1 and Course 5, followed by Umuahia Hub commissioning for Courses 2–4—each with its own native safety standard, 7-language glossary, and hands-on tool usage mastery.",
            "oem_manual_reference": "Aligned with Energiestro VOSS, ABB PowerStore, Amber Kinetics M32, Stornetic DuraStor, and Piller POWERBRIDGE OEM commissioning & sealed-rotor warranty boundaries.",
            "safety_framework_summary": "COURSE-NATIVE SAFETY STANDARD IN ALL 5 COURSES: Zero-tolerance sealed rotor rule, LOTO 0-RPM spin-down verification, <50V DC bus discharge checks, electronic RPM governor caps, and ring-fenced HSE reserves in EaaS contracts.",
            "requires_regulator_signoff": True,
            "safety_endorsed_by": safety_org,
            "linked_trade_course": created_courses[1],
            "summary": "5 x 48-hour courses (240h total) taking learners from energy storage fundamentals and EaaS financing to OEM-compliant flywheel commissioning, solar-flywheel hybrid microgrid design, and contained bench simulation.",
        }
        RoadmapCourse.objects.update_or_create(
            slug="flywheel-kinetic-energy-storage-microgrids",
            defaults={k: v for k, v in raw_defaults.items() if k in valid_fields},
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Seeded all {len(created_courses)} Flywheel courses with native safety standards, 7-language glossaries, tool usage mastery, and enriched RoadmapCourse."
            )
        )
