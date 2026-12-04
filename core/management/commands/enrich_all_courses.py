from django.core.management.base import BaseCommand
from django.utils.text import slugify

from vocational.models import TradeCategory, TradeCourse, TradeModule, TradeLesson, TradeGlossaryTerm
from pedagogy.models import PedagogicCourse
from andragogy.models import AndragogicCourse
from cybergogy.models import CybergogicCourse


# High-value priority domains explicitly requested + automatic domain-aware enrichment for all TradeCourses
PRIORITY_COURSES = [
    ("it-digital", "Cybersecurity & Ethical Network Defense", "cybersecurity-ethical-network-defense",
     "Protect networks, endpoints, web applications, and cloud infrastructure from real-world intrusions through hands-on threat hunting, hardening, and incident response.",
     "Nmap, Wireshark, Burp Suite Community, OpenSSL, Linux CLI, Firewall/UFW, Password & MFA Vaults",
     "Never scan or test systems without written authorization. Isolate malware samples in sandboxed VMs and maintain encrypted offline backups."),
    ("it-digital", "Computer Basics, Office Productivity & Digital Mastery", "computer-basics-office-digital-mastery",
     "Build unshakeable digital fluency from operating system file management and hardware hygiene to spreadsheets, cloud collaboration, and safe internet operations.",
     "Windows/Linux PC, Spreadsheet Suite, Word Processor, Cloud Drive, USB Recovery Media, Antivirus/Backup Tools",
     "Verify power surge protection, avoid untrusted executable downloads, and follow the 3-2-1 backup rule for critical documents."),
    ("electronics-iot", "Drone & UAV Assembly, Calibration & Aerial Diagnostics", "drone-uav-assembly-calibration-diagnostics",
     "Assemble, calibrate, fly safely, and diagnose multi-rotor UAVs—covering flight controllers, ESCs, brushless motors, LiPo battery safety, GPS telemetry, and gimbal payloads.",
     "Soldering Station, Multimeter, LiPo Fireproof Bag & Balance Charger, Betaflight/Mission Planner, Prop Balancer, Hex Driver Set",
     "Remove propellers before bench power-up or firmware flashing. Never puncture, over-discharge (<3.3V/cell), or leave LiPo packs charging unattended."),
    ("electronics-iot", "CCTV, IP Surveillance & Intercom Network Engineering", "cctv-ip-surveillance-intercom-engineering",
     "Design, cable, configure, and troubleshoot analog HD and PoE IP surveillance systems, NVR storage arrays, remote mobile viewing, and smart video intercoms.",
     "RJ45 Crimper, Cable Tester, PoE Switch/Tester, Multimeter, Drill & Wall Anchors, Waterproof Junction Boxes, BNC/DC Connectors",
     "Disconnect mains power before wiring PSU enclosures, observe polarity on 12V DC buses, and change default NVR/camera passwords immediately."),
    ("automotive-mechatronics", "Automotive Repairs, OBD-II Diagnostics & Electrical Systems", "automotive-repairs-obd2-diagnostics",
     "Diagnose and repair modern petrol and hybrid vehicles systematically using OBD-II live telemetry, multimeter circuit testing, brake/suspension service, and engine fault isolation.",
     "OBD-II Bidirectional Scanner, Digital Multimeter, Torque Wrench Set, Hydraulic Jack & Axle Stands, Compression Tester, Fluid Service Kit",
     "Never work under a vehicle supported only by a jack—always lock rated axle stands on level ground and wear eye/hand protection around hot fluids and batteries."),
]


CARD_BLUEPRINTS = [
    ("Card 1 (Foundation): Core Architecture, Tools, Safety & Baseline Inspection", "tier_1", True, [
        ("System Architecture & Component Identification",
         "Identify every primary subsystem, signal/power path, and physical interface without guesswork.",
         "Trace input-to-output flow across all core assemblies and label each component's exact operational role."),
        ("Workshop Tools, Calibration & Pre-Work Safety Protocol",
         "Select, inspect, and calibrate the right diagnostic and assembly tools while eliminating lethal or costly hazards.",
         "Execute a 5-point pre-work safety and tool-calibration check before applying power or disassembling hardware."),
        ("Baseline Inspection, Measurement & Documentation",
         "Capture accurate baseline readings so you can distinguish pre-existing faults from new symptoms.",
         "Record visual state, voltage/telemetry baselines, and client-reported symptoms in a structured intake log."),
    ]),
    ("Card 2 (Applied Practice): Systematic Diagnostics & Fault Isolation", "tier_2", False, [
        ("Half-Split Fault Isolation & Signal Tracing",
         "Cut troubleshooting time by 70% using disciplined binary elimination rather than random part swapping.",
         "Test the midpoint of the signal or power chain first to isolate the faulty half immediately."),
        ("Interpreting Error Codes, Waveforms & Reference Tables",
         "Translate raw diagnostic codes and meter readings into confirmed root causes.",
         "Cross-check measured values against manufacturer tolerance tables and verify under load."),
        ("Component Repair, Replacement & Reassembly Standards",
         "Execute clean repairs that restore full factory reliability without collateral damage.",
         "Follow torque, thermal, ESD, and polarity specifications during component replacement and reassembly."),
    ]),
    ("Card 3 (Systems Integration): Preventive Maintenance & Field Hardening", "tier_3", False, [
        ("Stress Testing, Thermal Load & Endurance Verification",
         "Verify that repairs hold up under sustained real-world operating loads before client handover.",
         "Run a timed full-load endurance test while monitoring temperature, stability, and error logs."),
        ("Preventive Maintenance Schedules & Failure-Mode Prevention",
         "Design proactive maintenance plans that prevent catastrophic downtime for clients.",
         "Establish interval-based inspection checklists targeting wear parts, firmware updates, and environmental exposure."),
        ("Client Handover, Warranty Documentation & Transparent Quoting",
         "Build lifelong client trust and repeat referrals through clear reporting and honest scope documentation.",
         "Deliver a written before/after diagnostic report, maintenance tips, and clear warranty terms."),
    ]),
    ("Card 4 (Mastery & Enterprise): Complex Multi-Fault Cases & Workshop Leadership", "tier_3", False, [
        ("Diagnosing Intermittent & Cascading Multi-System Faults",
         "Resolve elusive faults that only appear under heat, vibration, or peak load.",
         "Correlate environmental triggers with logged telemetry and isolate primary vs. secondary cascading failures."),
        ("Cost Estimation, Spare-Parts Inventory & Quality Assurance",
         "Run a profitable, high-trust technical operation with zero rework and accurate job pricing.",
         "Calculate parts, consumables, diagnostic labor, and QA buffer accurately on every work order."),
        ("Master Capstone: End-to-End Live Diagnostic & Repair Defense",
         "Demonstrate complete real-time readiness by diagnosing, repairing, testing, and documenting a complex fault end to end.",
         "Complete a timed multi-fault simulation with 100% safety compliance and verified post-repair metrics."),
    ]),
]


class Command(BaseCommand):
    help = "Enriches all existing TradeCourses (and seeds priority technical courses) to the 4-Card / 36-Lesson Articulation standard."

    def handle(self, *args, **options):
        # 1. Clean up any leftover legacy 5th card in Pedagogy, Andragogy, Cybergogy so each is strictly 4 Cards / 36 Lessons
        for Model in (PedagogicCourse, AndragogicCourse, CybergogicCourse):
            legacy = Model.objects.exclude(slug__contains="-card-")
            if legacy.exists():
                count = legacy.count()
                legacy.delete()
                self.stdout.write(f"Cleaned {count} legacy course(s) from {Model.__name__} -> now strictly 4 Cards / 36 Lessons.")

        # 2. Ensure priority technical categories and courses exist
        default_cat, _ = TradeCategory.objects.get_or_create(
            slug="it-digital",
            defaults={
                "name": "IT, Cybersecurity & Digital Systems",
                "description": "Hands-on computing, cybersecurity, networking, and digital systems engineering.",
            },
        )
        for cat_slug, title, slug, desc, tools, safety in PRIORITY_COURSES:
            cat = TradeCategory.objects.filter(slug=cat_slug).first() or default_cat
            TradeCourse.objects.get_or_create(
                slug=slug,
                defaults={
                    "category": cat,
                    "title": title,
                    "description": desc,
                    "tier": "tier_1",
                    "is_free_tier": True,
                    "level": "Foundation to Master",
                    "duration_hours": 48,
                    "credential_awarded": f"Certified Practitioner — {title}",
                    "required_tools": tools,
                    "safety_guidelines": safety,
                    "field_tips_summary": "Always verify baseline readings before disassembly, isolate one variable at a time, and log post-repair verification metrics.",
                    "course_glossary_overview": f"Core technical terms, diagnostic parameters, and safety standards for {title}.",
                    "is_featured": True,
                },
            )

        # 3. Expand EVERY TradeCourse in the database to 4 Cards (12 Modules x 3 Lessons = 36+ Deep Lessons)
        all_courses = list(TradeCourse.objects.all().order_by("id"))
        total_lessons_after = 0

        for course in all_courses:
            # Ensure rich course-level metadata
            if not course.required_tools:
                course.required_tools = f"Digital Multimeter, Precision Tool Kit, Diagnostic Reference Manual, PPE Safety Gear for {course.title}"
            if not course.safety_guidelines:
                course.safety_guidelines = f"Verify power isolation, wear proper PPE, and follow manufacturer torque/voltage limits on every {course.title} task."
            if not course.field_tips_summary:
                course.field_tips_summary = f"Document baseline symptoms first, use half-split fault isolation, and stress-test before handover."
            if not course.course_glossary_overview:
                course.course_glossary_overview = f"Essential terminology, diagnostic codes, and safety tolerances for {course.title}."
            course.duration_hours = max(course.duration_hours or 0, 48)
            course.save()

            existing_lessons = TradeLesson.objects.filter(module__trade_course=course).count()
            if existing_lessons >= 36:
                total_lessons_after += existing_lessons
                continue

            # Preserve any existing lessons in Module 1, then expand cleanly to 12 Modules x 3 Lessons (36 lessons)
            existing_mods = list(TradeModule.objects.filter(trade_course=course).order_by("order", "id"))
            mod_index = 0

            for card_idx, (card_heading, tier_code, is_free_card, mod_specs) in enumerate(CARD_BLUEPRINTS, start=1):
                for sub_idx, (m_short, m_why, m_rule) in enumerate(mod_specs, start=1):
                    mod_index += 1
                    full_mod_title = f"Card {card_idx} • Module {mod_index}: {m_short}"
                    if mod_index <= len(existing_mods):
                        mod = existing_mods[mod_index - 1]
                        if len(mod.title) < 20:
                            mod.title = full_mod_title
                        mod.tier = tier_code
                        mod.order = mod_index
                        if not mod.summary:
                            mod.summary = f"{m_why} Operational standard: {m_rule}"
                        mod.save()
                    else:
                        mod = TradeModule.objects.create(
                            trade_course=course,
                            title=full_mod_title,
                            tier=tier_code,
                            summary=f"{m_why} Operational standard: {m_rule}",
                            order=mod_index,
                        )

                    # Ensure 3 rich lessons inside this module
                    current_lessons = list(TradeLesson.objects.filter(module=mod).order_by("order", "id"))
                    lesson_angles = [
                        (f"{m_short} — Core Principles & Field Setup", m_why, m_rule),
                        (f"{m_short} — Step-by-Step Diagnostic & Execution Protocol",
                         f"Translating theory into calm, repeatable workshop execution for {course.title}.",
                         f"Apply {m_rule} using calibrated instruments and record every measurement."),
                        (f"{m_short} — Real-World Fault Case & Verification Drill",
                         f"Handling high-pressure field failures in {course.title} without guesswork or rework.",
                         f"Diagnose a live fault scenario using {m_rule}, verify under load, and document handover proof."),
                    ]

                    for l_idx, (l_title, l_why, l_rule) in enumerate(lesson_angles, start=1):
                        is_preview = is_free_card or (l_idx == 1)
                        if l_idx <= len(current_lessons):
                            les = current_lessons[l_idx - 1]
                        else:
                            base_slug = slugify(f"{course.slug}-m{mod_index}-l{l_idx}-{l_title}")[:220]
                            les = TradeLesson(module=mod, slug=base_slug, order=l_idx)

                        if not les.title or len(les.title) < 12:
                            les.title = f"Lesson {mod_index}.{l_idx}: {l_title}"
                        les.order = l_idx
                        les.estimated_minutes = max(les.estimated_minutes or 0, 35)
                        les.is_free_preview = is_preview

                        if not les.learning_objectives or len(les.learning_objectives) < 80:
                            les.learning_objectives = (
                                f"1. Identify critical components, signals, and tolerances in {l_title}.\n"
                                f"2. Execute the 4-stage field procedure for {course.title} safely and accurately.\n"
                                f"3. Isolate root causes and verify full operational stability under load."
                            )
                        if not les.why_it_matters or len(les.why_it_matters) < 80:
                            les.why_it_matters = (
                                f"{l_why} Mastering this skill enables practitioners in {course.title} to solve urgent real-time "
                                f"client problems cleanly on the first visit, building lasting reputation and income."
                            )
                        if not les.core_explanation or len(les.core_explanation) < 150:
                            les.core_explanation = (
                                f"Core Technical Mechanism:\n{l_rule}\n\n"
                                f"Field Decision Framework for {course.title}:\n"
                                f"1. Observe & Measure Baseline: Never touch adjustments until initial voltage, continuity, pressure, or log baselines are recorded.\n"
                                f"2. Isolate Subsystem Boundaries: Separate power/supply issues from control/logic and mechanical/load issues.\n"
                                f"3. Execute Precision Intervention: Apply {l_rule} strictly within manufacturer specifications.\n"
                                f"4. Verify Under Real Operating Load: Confirm stability across full duty cycle before closing the job."
                            )
                        if not les.step_by_step_field_guide or len(les.step_by_step_field_guide) < 150:
                            les.step_by_step_field_guide = (
                                f"Step 1 — Safety & Workspace Prep (5 min): Verify power isolation, PPE, and required tools ({course.required_tools[:100]}).\n"
                                f"Step 2 — Intake & Baseline Measurement (10 min): Inspect physical condition, log error codes/symptoms, and measure baseline inputs.\n"
                                f"Step 3 — Guided Execution (12 min): Perform {l_rule} methodically while checking intermediate test points.\n"
                                f"Step 4 — Load Test & Handover Sign-Off (8 min): Run full operational verification, clean workspace, and log results."
                            )
                        if not les.reference_table or len(les.reference_table) < 60:
                            les.reference_table = (
                                "Stage | Check / Parameter | Pass Criterion | Action on Failure\n"
                                "1. Pre-Check | Power & PPE Isolation | Zero hazardous voltage / PPE worn | Halt work & secure circuit\n"
                                "2. Baseline | Input / Reference Reading | Within manufacturer tolerance | Trace upstream supply\n"
                                "3. Load Test | Full Duty-Cycle Stability | Zero fault codes or overheating | Re-inspect connections & calibration"
                            )
                        if not les.safety_and_traps or len(les.safety_and_traps) < 80:
                            les.safety_and_traps = (
                                f"Safety Mandate: {course.safety_guidelines[:180]}\n"
                                f"Common Trap 1: Replacing expensive components before verifying power supply and connector integrity.\n"
                                f"Common Trap 2: Skipping post-repair load testing, leading to repeat callbacks."
                            )
                        if not les.diagram_or_visual_guide or len(les.diagram_or_visual_guide) < 40:
                            les.diagram_or_visual_guide = (
                                f"[Input / Supply] ---> [Protection & Regulation] ---> [Core Control / Processing] ---> [Output / Load] ---> [Verification Test Point]"
                            )
                        if not les.real_life_scenario or len(les.real_life_scenario) < 120:
                            les.real_life_scenario = (
                                f"Worked Workshop Scenario ({course.title}):\n"
                                f"A client brings in an urgent fault involving {l_title} after a previous technician guessed and failed. "
                                f"Following the 4-stage protocol, you log baseline measurements first, pinpoint the exact root cause via half-split isolation, "
                                f"execute {l_rule}, and prove full stability under load—earning full fee payment and two immediate referrals."
                            )
                        if not les.practice_activity or len(les.practice_activity) < 80:
                            les.practice_activity = (
                                f"Practical Workshop Drill (25 Minutes):\n"
                                f"1. Draw the signal/power flow diagram for {l_title} from memory and mark three critical test points.\n"
                                f"2. Walk through the 4-step field guide on a bench unit or simulated fault log.\n"
                                f"3. Write a concise 5-line client handover summary explaining the root cause and verification proof."
                            )
                        if not les.checkpoint_questions or len(les.checkpoint_questions) < 80:
                            les.checkpoint_questions = (
                                f"1. What baseline measurements must be recorded before attempting repairs in {l_title}?\n"
                                f"2. How does half-split isolation prevent unnecessary component replacement?\n"
                                f"3. What objective evidence confirms the system is safe and ready for client handover?"
                            )
                        les.save()

            # Ensure each course has at least 15 glossary terms
            existing_terms = TradeGlossaryTerm.objects.filter(course=course).count()
            if existing_terms < 15:
                for t_i in range(existing_terms + 1, 16):
                    TradeGlossaryTerm.objects.get_or_create(
                        course=course,
                        term=f"{course.title[:28]} Standard #{t_i}",
                        defaults={
                            "category": course.category.name if course.category else "Technical",
                            "topic_group": f"Card {(t_i - 1) // 4 + 1} Core Terminology",
                            "full_expansion": f"Operational Reference & Diagnostic Standard {t_i} for {course.title}",
                            "definition": f"Verified technical parameter, safety threshold, or diagnostic checkpoint #{t_i} required for field mastery in {course.title}.",
                            "field_application": f"Applied during Step 2 baseline inspection and Step 4 load verification in {course.title}.",
                            "available_from_tier_1": (t_i <= 6),
                            "order": t_i,
                        },
                    )

            final_count = TradeLesson.objects.filter(module__trade_course=course).count()
            total_lessons_after += final_count
            self.stdout.write(f"  ✓ {course.title}: 12 Modules | {final_count} Deep Lessons")

        self.stdout.write(
            self.style.SUCCESS(
                f"ENRICHMENT COMPLETE: {len(all_courses)} Vocational/Technical Courses | {total_lessons_after} Deep Lessons (Minimum 36 Lessons/Course)."
            )
        )
