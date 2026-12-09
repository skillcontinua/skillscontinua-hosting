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
    help = "Seed Desktop Workstation & Server Hardware Assembly & Diagnostics across Tiers 1-3 with 7-language glossary & quizzes."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="ict-workstation-server-engineering",
            defaults={
                "name": "ICT Hardware, Workstation & Server Engineering",
                "name_fr": "Matériel informatique, postes de travail et ingénierie des serveurs",
                "name_es": "Hardware TIC, estaciones de trabajo e ingeniería de servidores",
                "name_pt": "Hardware de TIC, estações de trabalho e engenharia de servidores",
                "name_sw": "Vifaa vya TEHAMA, Kompyuta Kuu na Uhandisi wa Seva",
                "name_ar": "أجهزة تقنية المعلومات ومحطات العمل وهندسة الخوادم",
                "name_ig": "Ngwá Kọmputa ICT, Workstation na Injinia Seva",
                "description": "Enterprise workstation assembly, ATX/EPS power diagnostics, ECC server maintenance, RAID storage, and ESD safety.",
                "logo_svg_or_icon": "bi-pc-display",
            },
        )

        tiers_spec = [
            {
                "tier": "tier_1",
                "is_free_tier": True,
                "level": "Foundation",
                "duration_hours": 14,
                "slug": "workstation-server-hardware-tier-1-foundation",
                "title": "Desktop Workstation & Server Hardware — Tier 1: ESD Safety, ATX Architecture & PSU Diagnostics",
                "title_fr": "Matériel de poste de travail et serveur — Niveau 1 : Sécurité ESD, architecture ATX et diagnostic d'alimentation",
                "title_es": "Hardware de estación de trabajo y servidor — Nivel 1: Seguridad ESD, arquitectura ATX y diagnóstico de fuentes",
                "title_pt": "Hardware de estação de trabalho e servidor — Nível 1: Segurança ESD, arquitetura ATX e diagnóstico de fontes",
                "title_sw": "Vifaa vya Kompyuta na Seva — Ngazi ya 1: Usalama wa ESD, Muundo wa ATX na Uchunguzi wa PSU",
                "title_ar": "أجهزة محطات العمل والخوادم — المستوى 1: سلامة التفريغ الكهروستاتيكي ومعمارية ATX وفحص مزود الطاقة",
                "title_ig": "Ngwá Workstation na Seva — Nzọụkwụ 1: Nchekwa ESD, Nhazi ATX na Nnyocha PSU",
                "description": "Master electrostatic discharge (ESD) bench safety, ATX/E-ATX motherboard subsystems, CPU/RAM architecture, and multimeter power-supply rail testing.",
                "credential_awarded": "Tier 1 Readiness Record — Workstation & Server Hardware",
                "required_tools": "1-Megaohm ESD Wrist Strap & Grounded Mat, Precision Magnetic Screwdriver Set (PH0/PH1/PH2), Digital Multimeter (CAT III 600V), PSU 24-Pin Tester, Thermal Paste (99% IPA wipes).",
                "safety_guidelines": "MANDATORY LOTO & ESD PROTOCOL: Disconnect AC mains before opening chassis. Never open a power supply enclosure (bulk capacitors hold 320-400V DC). Wear grounded 1-megaohm ESD wrist strap when handling CPUs, DIMMs, and motherboards.",
                "field_tips_summary": "Always test an unknown ATX PSU with a digital multimeter (+12V, +5V, +3.3V, and PWR_OK) before connecting it to a client motherboard—a failed +5VSB rail can destroy an expensive PCH chipset in milliseconds.",
                "course_glossary_overview": "Covers ESD, ATX, EPS12V, VRM, DDR4/DDR5, ECC RDIMM, NVMe PCIe lanes, IPMI/BMC, and Hardware RAID 1/5/10.",
            },
            {
                "tier": "tier_2",
                "is_free_tier": False,
                "level": "Intermediate",
                "duration_hours": 24,
                "slug": "workstation-server-hardware-tier-2-proficiency",
                "title": "Desktop Workstation & Server Hardware — Tier 2: Precision Assembly, ECC Memory & RAID Storage",
                "title_fr": "Matériel de poste de travail et serveur — Niveau 2 : Assemblage de précision, mémoire ECC et stockage RAID",
                "title_es": "Hardware de estación de trabajo y servidor — Nivel 2: Ensamblaje de precisión, memoria ECC y almacenamiento RAID",
                "title_pt": "Hardware de estação de trabalho e servidor — Nível 2: Montagem de precisão, memória ECC e armazenamento RAID",
                "title_sw": "Vifaa vya Kompyuta na Seva — Ngazi ya 2: Uunganishaji Sahihi, Kumbukumbu ya ECC na Hifadhi ya RAID",
                "title_ar": "أجهزة محطات العمل والخوادم — المستوى 2: التجميع الدقيق وذاكرة ECC وتخزين RAID",
                "title_ig": "Ngwá Workstation na Seva — Nzọụkwụ 2: Ịchịkọta Kọmputa Nke Ọma, ECC Memory na RAID Storage",
                "description": "Hands-on assembly of multi-core workstations and 1U/2U rack servers, thermal airflow tuning, BIOS/UEFI provisioning, and hardware RAID 1/5/10 array configuration.",
                "credential_awarded": "Tier 2 Practical Proficiency Certificate — Workstation & Server Technician",
                "required_tools": "ESD Bench Kit, Torque Driver (0.6 Nm), Infrared Thermometer, RJ45 Crimper & Cable Tester, Bootable Ventoy USB Diagnostic Suite.",
                "safety_guidelines": "Use two-person team lift for 2U/4U rack servers exceeding 20 kg. Verify rack rail locking latches and redundant PDU load balancing before energizing.",
                "field_tips_summary": "Populate DDR4/DDR5 memory in slots A2 and B2 first for daisy-chain motherboards; populating A1/B1 first causes signal reflection and boot loops at rated XMP/EXPO speeds.",
                "course_glossary_overview": "Practical bench standards for thermal paste spread, PWM fan curves, RAID rebuilds, and UEFI Secure Boot.",
            },
            {
                "tier": "tier_3",
                "is_free_tier": False,
                "level": "Advanced",
                "duration_hours": 32,
                "slug": "workstation-server-hardware-tier-3-professional",
                "title": "Desktop Workstation & Server Hardware — Tier 3: No-POST Diagnostics, BMC/IPMI & Enterprise Contracts",
                "title_fr": "Matériel de poste de travail et serveur — Niveau 3 : Diagnostic No-POST, BMC/IPMI et contrats d'entreprise",
                "title_es": "Hardware de estación de trabajo y servidor — Nivel 3: Diagnóstico No-POST, BMC/IPMI y contratos empresariales",
                "title_pt": "Hardware de estação de trabalho e servidor — Nível 3: Diagnóstico No-POST, BMC/IPMI e contratos empresariais",
                "title_sw": "Vifaa vya Kompyuta na Seva — Ngazi ya 3: Uchunguzi wa No-POST, BMC/IPMI na Mikataba ya Biashara",
                "title_ar": "أجهزة محطات العمل والخوادم — المستوى 3: تشخيص أعطال الإقلاع وإدارة BMC/IPMI وعقود المؤسسات",
                "title_ig": "Ngwá Workstation na Seva — Nzọụkwụ 3: Nnyocha No-POST, BMC/IPMI na Nkwekọrịta Ụlọ Ọrụ",
                "description": "Systematic isolation of no-POST, thermal throttling, VRM failure, and degraded RAID arrays using Q-Code/POST cards, BMC/IPMI System Event Logs, and SLA maintenance contracts.",
                "credential_awarded": "Tier 3 Master QR Credential & Competency Transcript — Enterprise Hardware Engineer",
                "required_tools": "Digital Multimeter, POST Debug Card, Thermal Camera / IR Probe, USB-to-TTL Serial Adapter, Spare Known-Good PSU & DDR4/DDR5 Test Modules.",
                "safety_guidelines": "Verify UPS pure-sine-wave output and earth-ground bonding (<2V Neutral-to-Earth) at client server rooms prior to commissioning.",
                "field_tips_summary": "Never initialize a degraded RAID array when replacing a failed disk—always assign the replacement drive as a Global Hot Spare or trigger a Rebuild so parity blocks remain intact.",
                "course_glossary_overview": "Master-level fault trees, IPMI out-of-band management, SLA quoting, and spare-part inventory BOMs.",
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

        # Modules & Lessons
        modules_data = [
            (
                created_courses["tier_1"],
                1,
                "tier_1",
                "Module 1: ESD Safety, LOTO Isolation & ATX/E-ATX Architecture",
                "Preventing latent electrostatic damage and mapping motherboard power & data buses.",
                [
                    {
                        "order": 1,
                        "title": "Bench ESD Protection, AC Isolation (LOTO) & ATX Rail Verification",
                        "is_free_preview": True,
                        "estimated_minutes": 35,
                        "learning_objectives": "1. Set up a 1-megaohm grounded ESD workstation.\n2. Isolate AC mains and discharge PSU bulk capacitors safely.\n3. Measure +12V, +5V, +3.3V, and PWR_OK rails within ATX ±5% tolerance.",
                        "why_it_matters": "A 100V electrostatic discharge—imperceptible to human touch—can puncture 5nm CPU/chipset gate oxide, causing intermittent crashes months after assembly.",
                        "core_explanation": "An ATX power supply converts 110–240V AC into regulated +12V (CPU/GPU/motors), +5V (USB/SATA logic), and +3.3V (M.2/chipset) DC rails. Before powering any motherboard, technicians verify rail voltages and the +5V PWR_OK (Power Good) signal.",
                        "step_by_step_field_guide": "1. Unplug the IEC C13 AC power cable and hold the chassis power button for 10 seconds to bleed residual capacitor charge.\n2. Clip your 1-megaohm ESD wrist strap to the grounded ESD mat or bare unpainted chassis frame.\n3. Connect a 24-pin PSU tester or bridge PS_ON# (green wire, Pin 16) to COM (black wire) and measure DC voltage on +12V, +5V, and +3.3V.",
                        "reference_table": {
                            "caption": "ATX 3.0 Power Supply DC Rail Voltage Tolerances",
                            "headers": ["Rail", "Wire Color", "Nominal Voltage", "Acceptable Range (±5%)", "Primary Load"],
                            "rows": [
                                ["+12V1 / +12V2", "Yellow", "+12.00 V", "11.40 V – 12.60 V", "CPU VRM, GPU PCIe, Cooling Fans"],
                                ["+5V", "Red", "+5.00 V", "4.75 V – 5.25 V", "USB Ports, 2.5\" SATA Drives, Legacy Logic"],
                                ["+3.3V", "Orange", "+3.30 V", "3.14 V – 3.47 V", "M.2 NVMe SSDs, Chipset I/O, RAM VPP"],
                                ["+5VSB", "Purple", "+5.00 V", "4.75 V – 5.25 V", "Standby Wake-on-LAN & Power Switch"],
                            ],
                        },
                        "safety_and_traps": "NEVER open a power supply metal housing—primary-side capacitors store 320–400V DC even when unplugged. Never use a zero-ohm wire for ESD grounding; the built-in 1-megaohm resistor protects you from shock.",
                        "diagram_or_visual_guide": "Refer to schematic: ATX Workstation Architecture, PSU Rails & ESD Grounding Topology.",
                        "visual_asset_path": "vocational/diagrams/workstation_architecture_esd_safety.svg",
                        "visual_caption": "ATX Workstation Architecture, +12V/+5V/+3.3V PSU Tolerances, and 1-Megaohm ESD Bench Protocol.",
                        "real_life_scenario": "A client brings in a workstation that powers on for 0.5 seconds and shuts off after a lightning surge. Multimeter testing reveals +5VSB is at 5.02V, but +12V drops to 9.8V under load, isolating a failed PSU without risking a replacement motherboard.",
                        "practice_activity": "Measure all four DC rails (+12V, +5V, +3.3V, +5VSB) on a bench ATX PSU and log whether each falls inside ±5% tolerance.",
                        "checkpoint_questions": "What is the minimum and maximum acceptable voltage on the +12V ATX rail? Why must an ESD wrist strap contain a 1-megaohm resistor?",
                        "structured_quiz": [
                            {
                                "question": "What is the acceptable ±5% DC voltage window for the +12V ATX power supply rail?",
                                "options": ["10.80V – 13.20V", "11.40V – 12.60V", "11.80V – 12.20V", "12.00V – 13.00V"],
                                "answer_index": 1,
                                "explanation": "±5% of 12.00V is ±0.60V, giving an acceptable operating range of 11.40V to 12.60V.",
                            },
                            {
                                "question": "Why does a professional ESD wrist strap include an inline 1-megaohm resistor?",
                                "options": ["To boost CPU clock speed", "To bleed static safely while limiting current in case of accidental live-voltage contact", "To discharge 400V PSU capacitors", "To test continuity"],
                                "answer_index": 1,
                                "explanation": "The 1-megaohm resistor dissipates static charge safely while protecting the technician from lethal current if they touch an energized conductor.",
                            },
                        ],
                    }
                ],
            ),
            (
                created_courses["tier_2"],
                2,
                "tier_2",
                "Module 2: Precision Workstation Assembly, ECC Memory & Hardware RAID",
                "Mechanical assembly tolerances, memory channel population, thermal airflow, and RAID 1/5/10.",
                [
                    {
                        "order": 1,
                        "title": "CPU/VRM Thermal Mounting, Dual-Channel Memory & Hardware RAID 1/5/10",
                        "is_free_preview": False,
                        "estimated_minutes": 45,
                        "learning_objectives": "1. Seat LGA/AM5 processors and apply uniform thermal interface material.\n2. Populate DDR4/DDR5/ECC RDIMM channels in optimal slots.\n3. Configure Hardware RAID 1, RAID 5, and RAID 10 arrays.",
                        "why_it_matters": "Improper standoff placement shorts motherboard traces, while wrong DIMM slot order or unverified RAID parity causes severe data loss.",
                        "core_explanation": "Modern workstations and servers require balanced memory channel population (A2/B2 first on daisy-chain boards) and redundant storage arrays (RAID 1 mirroring, RAID 5 distributed parity, or RAID 10 striped mirrors) for continuous uptime.",
                        "step_by_step_field_guide": "1. Verify brass chassis standoffs match exact motherboard mounting holes (remove any extra standoff underneath the PCB).\n2. Align the golden triangle on the CPU with the socket index mark; never touch LGA socket pins.\n3. Apply pea-sized or X-pattern thermal paste and tighten cooler screws in a diagonal cross-pattern.\n4. Initialize RAID 10 across 4 matched enterprise drives and verify Write-Back cache with BBU/supercapacitor protection.",
                        "reference_table": {
                            "caption": "Enterprise Hardware RAID Level Selection Matrix",
                            "headers": ["RAID Level", "Min Drives", "Usable Capacity", "Fault Tolerance", "Best Workload"],
                            "rows": [
                                ["RAID 1", "2", "50% (1/N)", "1 drive failure", "OS Boot Volume & Critical Small DB"],
                                ["RAID 5", "3", "(N - 1) / N", "1 drive failure", "File Servers & Read-Heavy Archives"],
                                ["RAID 10", "4", "50% (N / 2)", "1 drive per mirror pair", "High-IOPS Virtualization & ERP Databases"],
                            ],
                        },
                        "safety_and_traps": "TRAP: Leaving an unused brass standoff under a Micro-ATX/ATX motherboard creates a dead short on the +12V or +3.3V plane on first power-up.",
                        "diagram_or_visual_guide": "Refer to schematic: Enterprise Rack Server Airflow, ECC RAM & Hardware RAID 10 Diagnostics.",
                        "visual_asset_path": "vocational/diagrams/server_raid_post_diagnostics.svg",
                        "visual_caption": "2U Rack Server Front-to-Rear Airflow, ECC RDIMM Population, and RAID 1/5/10 Capacity Rules.",
                        "real_life_scenario": "An accounting firm needs a 2U server with 4x 2TB enterprise SAS drives for their ERP database. Configuring RAID 10 yields 4TB usable storage with high random write IOPS and zero parity rebuild penalty.",
                        "practice_activity": "Assemble a barebones workstation motherboard into an ATX chassis, verify standoff alignment, and run a 15-minute thermal stress test.",
                        "checkpoint_questions": "What is the usable capacity of 4x 4TB drives in RAID 5 vs. RAID 10?",
                        "structured_quiz": [
                            {
                                "question": "With four 4TB drives configured in Hardware RAID 10, what is the total usable storage capacity?",
                                "options": ["16 TB", "12 TB", "8 TB", "4 TB"],
                                "answer_index": 2,
                                "explanation": "RAID 10 provides 50% usable capacity (N/2), yielding 8 TB across four 4TB drives while maximizing random write IOPS.",
                            }
                        ],
                    }
                ],
            ),
            (
                created_courses["tier_3"],
                3,
                "tier_3",
                "Module 3: No-POST Isolation, BMC/IPMI Telemetry & Enterprise SLAs",
                "Diagnosing dead-on-arrival boards, reading Q-Codes/SEL logs, and structuring corporate maintenance contracts.",
                [
                    {
                        "order": 1,
                        "title": "Minimum-Boot No-POST Isolation, IPMI Event Logs & RAID Recovery",
                        "is_free_preview": False,
                        "estimated_minutes": 50,
                        "learning_objectives": "1. Isolate no-POST failures using minimum-boot bench methodology.\n2. Read BMC/IPMI System Event Logs (SEL) and Q-Code LEDs.\n3. Rebuild degraded RAID arrays safely without data destruction.",
                        "why_it_matters": "Replacing whole servers blindly wastes thousands of dollars; structured diagnostic isolation pinpoints the exact failed DIMM, VRM phase, or CMOS battery in minutes.",
                        "core_explanation": "When a workstation or server powers on with no video (No-POST), strip the system to Minimum Boot Configuration (CPU0, single DIMM in A1/A2, known-good PSU, onboard/BMC video) and read diagnostic Q-Codes or IPMI hardware logs.",
                        "step_by_step_field_guide": "1. Connect via dedicated IPMI/BMC management port or inspect onboard Q-Code / EZ-Debug LEDs (CPU, DRAM, VGA, BOOT).\n2. Measure CR2032 CMOS battery voltage (must be >= 3.00V DC; below 2.7V causes BIOS corruption and boot hangs).\n3. Swap DIMMs one stick at a time in slot A2 to isolate faulty memory ranks.\n4. For a degraded RAID array, insert a matching enterprise drive and verify automatic Rebuild status rather than 'Initialize'.",
                        "reference_table": {
                            "caption": "No-POST Diagnostic LED & Beep Isolation Matrix",
                            "headers": ["Indicator", "Primary Subsystem", "First Diagnostic Check", "Corrective Action"],
                            "rows": [
                                ["CPU LED Solid", "Processor / EPS12V", "Check 8-pin EPS12V plug & bent socket pins", "Reseat CPU/EPS cable or update BIOS Flashback"],
                                ["DRAM LED Solid", "Memory Channel", "Test 1 DIMM in Slot A2; clean gold contacts", "Replace faulty DIMM or clear CMOS"],
                                ["VGA LED Solid", "PCIe GPU / Riser", "Reseat GPU in top PCIe x16 slot & 6+2 power", "Test with known-good diagnostic GPU"],
                                ["CMOS Checksum Err", "RTC Battery", "Measure CR2032 cell with multimeter", "Replace CR2032 (3.3V) & reload BIOS defaults"],
                            ],
                        },
                        "safety_and_traps": "CRITICAL DATA TRAP: Never select 'Create Virtual Disk' or 'Initialize' on a degraded RAID array containing client data—this overwrites the partition table and parity metadata.",
                        "diagram_or_visual_guide": "Refer to schematic: No-POST / Debug LED Isolation Sequence.",
                        "visual_asset_path": "vocational/diagrams/server_raid_post_diagnostics.svg",
                        "visual_caption": "Systematic No-POST Isolation Sequence: BMC SEL -> Minimum Boot -> Q-Code -> CMOS Cell.",
                        "real_life_scenario": "A clinic server halts with a DRAM debug LED after a power outage. Testing each of the 4 ECC RDIMMs individually in slot A1 identifies 1 shorted module, restoring full server operation in 20 minutes.",
                        "practice_activity": "Perform a timed minimum-boot isolation on a simulated no-POST bench system and document the fault report.",
                        "checkpoint_questions": "What action must you NEVER take when replacing a failed drive in a degraded RAID 5 array?",
                        "structured_quiz": [
                            {
                                "question": "A server fails to POST and halts on the DRAM diagnostic LED. What is the fastest deterministic isolation step?",
                                "options": ["Reinstall the operating system", "Strip to minimum boot with a single known-good DIMM in primary slot A2", "Replace the RAID controller", "Format all NVMe drives"],
                                "answer_index": 1,
                                "explanation": "Testing one DIMM at a time in the primary slot isolates a defective memory stick or channel within minutes.",
                            }
                        ],
                    }
                ],
            ),
        ]

        for course, mod_order, tier_code, mod_title, mod_summary, lessons in modules_data:
            mod, _ = TradeModule.objects.update_or_create(
                trade_course=course,
                order=mod_order,
                defaults={
                    "title": mod_title,
                    "tier": tier_code,
                    "summary": mod_summary,
                },
            )
            for l_spec in lessons:
                lesson, _ = TradeLesson.objects.update_or_create(
                    module=mod,
                    order=l_spec["order"],
                    defaults={
                        "title": l_spec["title"],
                        "is_free_preview": l_spec["is_free_preview"],
                        "estimated_minutes": l_spec["estimated_minutes"],
                        "learning_objectives": l_spec["learning_objectives"],
                        "why_it_matters": l_spec["why_it_matters"],
                        "core_explanation": l_spec["core_explanation"],
                        "step_by_step_field_guide": l_spec["step_by_step_field_guide"],
                        "reference_table": l_spec["reference_table"],
                        "safety_and_traps": l_spec["safety_and_traps"],
                        "diagram_or_visual_guide": l_spec["diagram_or_visual_guide"],
                        "visual_asset_path": l_spec["visual_asset_path"],
                        "visual_caption": l_spec["visual_caption"],
                        "real_life_scenario": l_spec["real_life_scenario"],
                        "practice_activity": l_spec["practice_activity"],
                        "checkpoint_questions": l_spec["checkpoint_questions"],
                        "structured_quiz": l_spec["structured_quiz"],
                    },
                )

                quiz, _ = Quiz.objects.update_or_create(
                    title=f"{course.get_tier_display()} Checkpoint: {lesson.title}",
                    tier=tier_code,
                    trade_course=course,
                    trade_module=mod,
                    lesson=lesson,
                    defaults={
                        "instructions": "Answer all diagnostic and safety scenarios accurately (75% passing threshold).",
                        "quiz_type": "final_exam" if tier_code == "tier_3" else "module_test",
                        "passing_score_percentage": 80 if tier_code == "tier_3" else 75,
                        "time_limit_minutes": 20,
                    },
                )
                for q_idx, q_item in enumerate(l_spec["structured_quiz"], start=1):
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

        # 7-Language Glossary Terms attached to Tier 1 course (available from Tier 1)
        glossary_entries = [
            {
                "term": "ESD",
                "full_expansion": "Electrostatic Discharge",
                "topic_group": "safety",
                "definition": "Sudden flow of static electricity between two objects that can silently destroy delicate CPU, RAM, and motherboard micro-circuits.",
                "definition_fr": "Décharge électrostatique soudaine pouvant détruire silencieusement les microcircuits du processeur, de la RAM et de la carte mère.",
                "definition_es": "Descarga electrostática repentina que puede destruir silenciosamente los microcircuitos de CPU, RAM y placa base.",
                "definition_pt": "Descarga eletrostática repentina que pode destruir silenciosamente os microcircuitos de CPU, RAM e placa-mãe.",
                "definition_sw": "Mshtuko wa umeme tuli unaoweza kuharibu saketi nyeti za CPU, RAM na ubao mama bila kuonekana.",
                "definition_ar": "تفريغ كهروستاتيكي مفاجئ يمكن أن يتلف الدوائر الدقيقة للمعالج والذاكرة واللوحة الأم بصمت.",
                "definition_ig": "Ọkụ eletrik dị nwayọọ nke nwere ike imebi obere sekit CPU, RAM na motherboard n'ekwughị okwu.",
                "field_application": "Always wear a 1-megaohm grounded ESD wrist strap on an ESD mat before touching unshielded PCBs.",
            },
            {
                "term": "ECC RDIMM",
                "full_expansion": "Error-Correcting Code Registered Dual In-Line Memory Module",
                "topic_group": "equipment",
                "definition": "Server-grade RAM with extra parity bits and a register chip that automatically detects and corrects single-bit memory corruption to prevent server crashes.",
                "definition_fr": "Mémoire serveur avec bits de parité corrigeant automatiquement les erreurs binaires pour éviter les plantages.",
                "definition_es": "Memoria de servidor con bits de paridad que detecta y corrige errores de un solo bit para evitar caídas.",
                "definition_pt": "Memória de servidor com bits de paridade que detecta e corrige erros de bit único para evitar travamentos.",
                "definition_sw": "Kumbukumbu ya seva yenye uwezo wa kugundua na kurekebisha makosa madogo ya data kiotomatiki.",
                "definition_ar": "ذاكرة خوادم مزودة ببتات تصحيح الأخطاء لاكتشاف وإصلاح أخطاء الذاكرة تلقائياً ومنع توقف الخادم.",
                "definition_ig": "Memory seva nwere ikike ịchọpụta na idozi njehie data n'onwe ya ka seva ghara ịkwụsị.",
                "field_application": "Never mix unbuffered UDIMMs with Registered RDIMMs on the same server motherboard.",
            },
            {
                "term": "IPMI / BMC",
                "full_expansion": "Intelligent Platform Management Interface / Baseboard Management Controller",
                "topic_group": "tools",
                "definition": "Dedicated out-of-band management microcontroller on enterprise servers allowing remote power cycling, thermal fan telemetry, and BIOS console access even when the OS is offline.",
                "definition_fr": "Microcontrôleur de gestion hors bande permettant le redémarrage à distance, la télémétrie thermique et l'accès BIOS même serveur éteint.",
                "definition_es": "Microcontrolador de gestión fuera de banda que permite reinicio remoto, telemetría térmica y consola BIOS aunque el SO esté caído.",
                "definition_pt": "Microcontrolador de gerenciamento fora de banda para reinício remoto, telemetria térmica e console BIOS mesmo com o SO offline.",
                "definition_sw": "Kidhibiti maalum cha seva kinachoruhusu kuwasha, kuzima na kukagua joto kwa mbali hata mfumo ukiwa umezimwa.",
                "definition_ar": "وحدة تحكم مستقلة في الخوادم تتيح إعادة التشغيل عن بُعد ومراقبة الحرارة والوصول إلى BIOS حتى عند تعطل نظام التشغيل.",
                "definition_ig": "Obere kọmputa nlekọta n'ime seva na-enye ohere ịgbanyụ ma ọ bụ ịmalite seva site n'ebe dị anya.",
                "field_application": "Inspect the BMC System Event Log (SEL) first during any enterprise server fault triage.",
            },
            {
                "term": "RAID 10",
                "full_expansion": "Redundant Array of Independent Disks Level 1+0 (Striped Mirrors)",
                "topic_group": "equipment",
                "definition": "Storage architecture combining disk mirroring (RAID 1) and striping (RAID 0) across at least 4 drives, delivering 50% capacity, high random IOPS, and fast rebuilds.",
                "definition_fr": "Architecture combinant mise en miroir et entrelacement sur au moins 4 disques pour de hautes performances et une tolérance aux pannes.",
                "definition_es": "Arquitectura que combina espejo y fraccionamiento en al menos 4 discos para alto rendimiento IOPS y redundancia.",
                "definition_pt": "Arquitetura que combina espelhamento e distribuição em pelo menos 4 discos para alto desempenho e tolerância a falhas.",
                "definition_sw": "Mfumo wa kuhifadhi data unaochanganya nakala pacha na mgawanyo kwenye diski 4 au zaidi kwa kasi na usalama.",
                "definition_ar": "بنية تخزين تجمع بين النسخ المتطابق والتوزيع عبر 4 أقراص على الأقل لتوفير أداء عالٍ وحماية من تعطل الأقراص.",
                "definition_ig": "Nhazi nchekwa data na-ejikọta diski 4 ma ọ bụ karịa maka ọsọ dị elu na nchekwa data.",
                "field_application": "Recommended for database, virtualization, and hospital/enterprise ERP servers.",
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

        # Link priority RoadmapCourse to the live Tier 1 TradeCourse
        roadmap_qs = RoadmapCourse.objects.filter(
            slug="desktop-workstation-server-hardware-assembly-diagnostics"
        )
        updated_roadmap = roadmap_qs.update(
            linked_trade_course=created_courses["tier_1"],
            development_status="live",
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Seeded Tier 1-3 Workstation & Server Hardware courses ({len(created_courses)} tiers), "
                f"{len(glossary_entries)} multilingual glossary terms, and linked {updated_roadmap} RoadmapCourse record(s)."
            )
        )