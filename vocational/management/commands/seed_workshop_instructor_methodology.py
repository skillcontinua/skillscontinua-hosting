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
    help = "Seed Workshop Instructor Methodology, Practical Grading & Safety Supervision across Tiers 1-3."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="technical-pedagogy-hub-supervision",
            defaults={
                "name": "Technical Pedagogy, Practical Assessment & Workshop Supervision",
                "name_fr": "Pédagogie technique, évaluation pratique et supervision d'atelier",
                "name_es": "Pedagogía técnica, evaluación práctica y supervisión de taller",
                "name_pt": "Pedagogia técnica, avaliação prática e supervisão de oficina",
                "name_sw": "Ufundishaji wa Kiufundi, Tathmini ya Vitendo na Usimamizi wa Karakana",
                "name_ar": "أصول التدريس التقني والتقييم العملي والإشراف على الورش",
                "name_ig": "Nkuzi Nka, Nyocha Ọrụ Aka na Nlekọta Ụlọ Ọrụ",
                "description": "Instructor certification for vocational training hubs: LOTO safety gatekeeping, 4-stage bench demonstrations, objective rubrics, and QR credential moderation.",
                "logo_svg_or_icon": "bi-shield-check",
            },
        )

        tiers_spec = [
            {
                "tier": "tier_1",
                "is_free_tier": True,
                "level": "Foundation",
                "duration_hours": 12,
                "slug": "workshop-instructor-methodology-tier-1-foundation",
                "title": "Workshop Instructor Methodology — Tier 1: Bench Safety Supervision, LOTO & 4-Stage Demos",
                "title_fr": "Méthodologie des formateurs d'atelier — Niveau 1 : Sécurité, LOTO et démonstrations en 4 étapes",
                "title_es": "Metodología de instructores de taller — Nivel 1: Seguridad, LOTO y demostraciones en 4 etapas",
                "title_pt": "Metodologia de instrutores de oficina — Nível 1: Segurança, LOTO e demonstrações em 4 etapas",
                "title_sw": "Mbinu za Wakufunzi wa Karakana — Ngazi ya 1: Usalama, LOTO na Maonyesho ya Hatua 4",
                "title_ar": "منهجية مدربي الورش — المستوى 1: الإشراف على السلامة وعزل الطاقة والعروض التوضيحية",
                "title_ig": "Usoro Ndị Nkuzi Ụlọ Ọrụ — Nzọụkwụ 1: Nchekwa, LOTO na Ngosi Nzọụkwụ 4",
                "description": "Master workshop hazard zoning, Lockout/Tagout (LOTO) trainee gatekeeping, PPE enforcement, and the 4-stage skill demonstration model.",
                "credential_awarded": "Tier 1 Readiness Record — Workshop Safety & Instructional Delivery",
                "required_tools": "Personal LOTO Padlock & Tag Kit, RCD/GFCI Socket Tester, Non-Contact Voltage Detector, Class ABC/CO2 Extinguisher Checklist, Lab Safety Audit Clipboard.",
                "safety_guidelines": "ZERO-TOLERANCE ENERGIZATION GATE: No trainee may energize AC mains, high-current DC battery banks, or rotating machinery until the instructor verifies LOTO removal, polarity, and PPE compliance.",
                "field_tips_summary": "Demonstrate every physical procedure twice: first silently at normal professional speed so learners grasp the whole rhythm, then step-by-step with verbal safety commentary.",
                "course_glossary_overview": "Covers LOTO, PPE, JSA (Job Safety Analysis), RCD/GFCI, Psychomotor Scaffolding, and Formative Checkpoints.",
            },
            {
                "tier": "tier_2",
                "is_free_tier": False,
                "level": "Intermediate",
                "duration_hours": 20,
                "slug": "workshop-instructor-methodology-tier-2-proficiency",
                "title": "Workshop Instructor Methodology — Tier 2: Objective Practical Rubrics & Competency Grading",
                "title_fr": "Méthodologie des formateurs d'atelier — Niveau 2 : Grilles d'évaluation pratiques et notation",
                "title_es": "Metodología de instructores de taller — Nivel 2: Rúbricas prácticas objetivas y calificación",
                "title_pt": "Metodologia de instrutores de oficina — Nível 2: Rubricas práticas objetivas e avaliação",
                "title_sw": "Mbinu za Wakufunzi wa Karakana — Ngazi ya 2: Vigezo vya Tathmini ya Vitendo",
                "title_ar": "منهجية مدربي الورش — المستوى 2: معايير التقييم العملي الموضوعي",
                "title_ig": "Usoro Ndị Nkuzi Ụlọ Ọrụ — Nzọụkwụ 2: Ntụle Ọrụ Aka na Nnyocha Nka",
                "description": "Design and administer measurable 100-point bench rubrics with Pass/Auto-Fail safety gates, tolerance verification, and structured fault-injection exams.",
                "credential_awarded": "Tier 2 Certified Practical Assessor — Training Hub Examiner",
                "required_tools": "Calibrated Reference Multimeter, Torque Verification Driver, Standardized Practical Rubric Sheets, Fault-Injected Training Rigs.",
                "safety_guidelines": "When setting up fault-injection practical exams, document every seeded fault on a master key and restore all training rigs to safe baseline before dismissal.",
                "field_tips_summary": "Anchor every rubric criterion to an observable physical measurement (e.g., voltage within ±5%, torque at 0.6 Nm, zero exposed copper) rather than subjective impressions.",
                "course_glossary_overview": "Covers Criterion-Referenced Grading, Gate-0 Auto-Fail Rules, Inter-Rater Reliability, and Fault-Injection Rig Design.",
            },
            {
                "tier": "tier_3",
                "is_free_tier": False,
                "level": "Advanced",
                "duration_hours": 28,
                "slug": "workshop-instructor-methodology-tier-3-professional",
                "title": "Workshop Instructor Methodology — Tier 3: Hub Quality Assurance, Moderation & Donor Audits",
                "title_fr": "Méthodologie des formateurs d'atelier — Niveau 3 : Assurance qualité, modération et audits",
                "title_es": "Metodología de instructores de taller — Nivel 3: Aseguramiento de calidad, moderación y auditorías",
                "title_pt": "Metodologia de instrutores de oficina — Nível 3: Garantia de qualidade, moderação e auditorias",
                "title_sw": "Mbinu za Wakufunzi wa Karakana — Ngazi ya 3: Uhakiki wa Ubora na Ukaguzi",
                "title_ar": "منهجية مدربي الورش — المستوى 3: ضمان جودة المراكز والتدقيق واعتماد الشهادات",
                "title_ig": "Usoro Ndị Nkuzi Ụlọ Ọrụ — Nzọụkwụ 3: Nlekọta Ogo Ụlọ Ọrụ na Nyocha Asambodo",
                "description": "Lead multi-bay training hubs, run dual-assessor spot moderation, maintain ISO-aligned equipment calibration logs, and audit QR credential telemetry for donors and employers.",
                "credential_awarded": "Tier 3 Lead Master Instructor & Hub QA Auditor Credential (SC-CERT)",
                "required_tools": "Hub Calibration Register, Incident & Near-Miss Root-Cause Log, Dual-Assessor Moderation Sample Forms, SkillsContinua Telemetry Portal.",
                "safety_guidelines": "Conduct weekly RCD trip-time tests, fire-extinguisher pressure audits, and first-aid kit replenishment before admitting new scholarship cohorts.",
                "field_tips_summary": "Audit at least 20% of practical assessments via blind dual-assessor moderation so employer partners trust that a Distinction grade in Owerri matches the exact same standard in Nairobi or Accra.",
                "course_glossary_overview": "Covers Dual-Assessor Moderation, Calibration Traceability, Near-Miss CAPA, and Cohort Telemetry Reporting.",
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

        modules_data = [
            (
                created_courses["tier_1"],
                1,
                "tier_1",
                "Module 1: Workshop Zoning, LOTO Gatekeeping & 4-Stage Skill Demonstrations",
                "Controlling physical hazards in multi-bench workshops and structuring high-retention practical demos.",
                [
                    {
                        "order": 1,
                        "title": "Cold vs. Live Bay Zoning, Pre-Energization LOTO & 4-Stage Demos",
                        "is_free_preview": True,
                        "estimated_minutes": 40,
                        "learning_objectives": "1. Segregate Cold Diagnostic Zones from Live Energized Test Bays.\n2. Enforce a 4-point pre-energization LOTO & PPE sign-off gate.\n3. Deliver the 4-stage psychomotor demonstration cycle.",
                        "why_it_matters": "Novice trainees frequently energize miswired circuits or bypass ESD/LOTO steps when rushed; structured bay zoning and instructor sign-off gates eliminate preventable shop injuries.",
                        "core_explanation": "Effective vocational instruction separates de-energized assembly/triage (Zone A: Cold Bench) from RCD-protected live testing (Zone B: Live Bay). Instructors teach physical tasks using four stages: Briefing, Silent Real-Time Demo, Annotated Breakdown, and Supervised Return-Demo.",
                        "step_by_step_field_guide": "1. Inspect trainee PPE (safety glasses, closed insulated shoes, no rings/watches) before issuing tools.\n2. Require trainees to apply their personal LOTO padlock and tag on the bay isolator during wiring.\n3. Conduct the 4-point pre-energization check (PPE, LOTO removal, multimeter continuity/polarity, clear emergency exit) before closing the breaker.\n4. Run the 4-stage demo cycle and require each trainee to narrate safety checks aloud during their return-demo.",
                        "reference_table": {
                            "caption": "Training Hub Bay Supervision & Ratio Standards",
                            "headers": ["Bay Type", "Max Trainee:Instructor Ratio", "Mandatory Protection", "Energization Authority"],
                            "rows": [
                                ["Zone A: Cold Assembly / ESD", "8 : 1", "1-MOhm ESD Mat & Strap", "No AC/High-DC Mains Allowed"],
                                ["Zone B: Low-Voltage DC (<48V)", "6 : 1", "Inline Fuse & Current-Limited PSU", "Trainee after Continuity Check"],
                                ["Zone C: Live AC / Solar / Inverter", "4 : 1", "30mA RCD + LOTO + Insulated Mat", "Instructor Physical Sign-Off Only"],
                            ],
                        },
                        "safety_and_traps": "TRAP: Allowing one trainee to energize a shared power strip while another trainee still has hands inside an open chassis. Each bench bay must have an independent lockable isolator.",
                        "diagram_or_visual_guide": "Refer to schematic: Workshop Safety Supervision, Zone Control & LOTO Gatekeeping.",
                        "visual_asset_path": "vocational/diagrams/workshop_safety_supervision_zones.svg",
                        "visual_caption": "Cold vs. Live Bay Zoning, 4-Point Pre-Energization Gate, and 4-Stage Demonstration Cycle.",
                        "real_life_scenario": "During a solar inverter lab, a trainee reverses battery DC polarity on a 48V busbar. Because the instructor enforced a mandatory Zone C pre-energization multimeter check before removing the LOTO tag, the reversed leads are caught with zero equipment damage.",
                        "practice_activity": "Conduct a 10-minute 4-stage demonstration of multimeter continuity and polarity testing with a peer acting as trainee.",
                        "checkpoint_questions": "What is the maximum trainee-to-instructor ratio in a Live AC/Solar test bay? Why is Stage 2 of a skill demonstration performed silently?",
                        "structured_quiz": [
                            {
                                "question": "In the 4-Stage Practical Demonstration Cycle, why is Stage 2 performed silently at normal professional speed?",
                                "options": ["To save class time", "So trainees form a clear mental picture of the complete, uninterrupted workflow before technical details are layered on", "Because tools are too loud", "To test trainee hearing"],
                                "answer_index": 1,
                                "explanation": "A silent real-time demonstration lets learners observe proper posture, rhythm, and tool handling holistically before Step 3 breaks down technical tolerances.",
                            },
                            {
                                "question": "What must happen before a trainee energizes a circuit in Zone C (Live AC / Solar / Inverter Bay)?",
                                "options": ["The trainee asks a classmate to watch", "The instructor completes the 4-point pre-energization check and authorizes LOTO removal", "The trainee wears cloth gloves only", "The breaker is switched on for 1 second to test"],
                                "answer_index": 1,
                                "explanation": "Zone C requires direct instructor verification of PPE, LOTO removal, multimeter continuity/polarity, and clear emergency access.",
                            },
                        ],
                    }
                ],
            ),
            (
                created_courses["tier_2"],
                2,
                "tier_2",
                "Module 2: Criterion-Referenced Practical Rubrics & Fault-Injection Exams",
                "Eliminating grading bias with measurable tolerances and Gate-0 safety auto-fail rules.",
                [
                    {
                        "order": 1,
                        "title": "Designing 100-Point Bench Rubrics with Gate-0 Safety Auto-Fail",
                        "is_free_preview": False,
                        "estimated_minutes": 45,
                        "learning_objectives": "1. Structure a 100-point rubric (35% Diagnostics, 40% Workmanship, 25% Commissioning).\n2. Enforce Gate-0 Safety & LOTO Auto-Fail criteria.\n3. Seed reversible faults for standardized practical exams.",
                        "why_it_matters": "If an instructor awards 80% to a neat installation that has an ungrounded chassis or bypassed fuse, a dangerous technician receives a credential.",
                        "core_explanation": "SkillsContinua practical exams pair a mandatory Gate-0 Safety Pass/Fail prerequisite with three weighted scoring domains: Diagnostic Accuracy (35%), Workmanship & Tolerance Spec (40%), and Functional Load Commissioning (25%).",
                        "step_by_step_field_guide": "1. Define Gate-0 critical safety actions (LOTO, polarity check, earth continuity, PPE); any violation halts the exam immediately with a score of 0%.\n2. Replace vague rubric phrases ('good soldering') with binary physical tolerances ('wetting angle < 45 degrees, zero cold joints or bridges').\n3. Seed 2 documented, non-destructive faults on each exam rig (e.g., blown inline fuse, misseated RAM stick) and time the trainee's isolation log.",
                        "reference_table": {
                            "caption": "SkillsContinua 100-Point Practical Assessment Rubric Blueprint",
                            "headers": ["Rubric Component", "Weight", "Verification Method", "Passing Requirement"],
                            "rows": [
                                ["Gate 0: Safety & LOTO", "Prerequisite", "Direct Instructor Observation", "100% Mandatory (Any breach = Auto-Fail)"],
                                ["Domain 1: Diagnostics", "35 pts", "Measured Multimeter / Fault Log", "Correct root cause & readings within ±5%"],
                                ["Domain 2: Workmanship", "40 pts", "Physical / Torque / Visual Audit", "Meets mechanical, thermal & routing spec"],
                                ["Domain 3: Commissioning", "25 pts", "Full Load Test & Job-Sheet Sign-Off", "Stable operation & complete client report"],
                            ],
                        },
                        "safety_and_traps": "TRAP: Seeding live high-voltage hazards as exam faults. Exam faults must always be safe, isolated component or configuration faults (open fuse, swapped sensor wire, CMOS settings).",
                        "diagram_or_visual_guide": "Refer to schematic: Objective Practical Rubric & QR Credential Audit Architecture.",
                        "visual_asset_path": "vocational/diagrams/practical_rubric_credential_audit.svg",
                        "visual_caption": "100-Point Practical Rubric Weighting, Gate-0 Auto-Fail Rule, and Grade Thresholds.",
                        "real_life_scenario": "During a Tier 2 assessment, a candidate completes a clean PC assembly in 25 minutes but forgets to unplug the AC cord before installing a PCIe card. Gate-0 triggers an immediate halt and coaching debrief, preventing a dangerous habit from entering the workforce.",
                        "practice_activity": "Draft a 10-line binary checklist rubric for a trade task in your workshop with explicit numerical tolerances.",
                        "checkpoint_questions": "What happens to a candidate's overall practical exam score if they violate a Gate-0 Safety rule despite scoring 95% on workmanship?",
                        "structured_quiz": [
                            {
                                "question": "A candidate scores 92/100 across Diagnostics, Workmanship, and Commissioning, but bypasses LOTO during wiring. What is their official exam outcome?",
                                "options": ["Pass with Distinction", "Pass with 85% after a 7-point deduction", "Automatic Fail (0%) due to Gate-0 Safety violation", "Conditional Pass"],
                                "answer_index": 2,
                                "explanation": "Gate-0 Safety & LOTO is a non-negotiable prerequisite; any breach caps the exam at 0% and requires safety remediation.",
                            }
                        ],
                    }
                ],
            ),
            (
                created_courses["tier_3"],
                3,
                "tier_3",
                "Module 3: Training Hub Quality Assurance, Moderation & Donor Audits",
                "Dual-assessor moderation, instrument calibration logs, and auditable QR credential governance.",
                [
                    {
                        "order": 1,
                        "title": "Dual-Assessor Spot Moderation, Instrument Calibration & Credential Governance",
                        "is_free_preview": False,
                        "estimated_minutes": 45,
                        "learning_objectives": "1. Execute 20% blind dual-assessor moderation across cohorts.\n2. Maintain annual multimeter and torque-driver calibration records.\n3. Audit QR credential issuance and donor telemetry metrics.",
                        "why_it_matters": "Employers and grant donors rely on consistent grading across every partner hub; unmoderated grading erodes credential credibility.",
                        "core_explanation": "Lead instructors maintain hub accreditation by conducting blind dual-assessor spot checks on at least 20% of practical exams, logging test-instrument calibration dates, and verifying that every SC-CERT credential links to a signed practical job sheet.",
                        "step_by_step_field_guide": "1. Assign a second certified assessor to independently score 20% of practical assessments without viewing the primary assessor's sheet.\n2. Reconcile any score variance > 5 percentage points through joint evidence review.\n3. Verify all hub multimeters and torque tools carry valid calibration stickers and weekly battery/lead checks.\n4. Audit cohort completion logs against the SkillsContinua Partner Impact Telemetry portal.",
                        "reference_table": {
                            "caption": "Hub Quality Assurance & Moderation Cadence",
                            "headers": ["QA Control", "Frequency", "Sample / Scope", "Escalation Threshold"],
                            "rows": [
                                ["RCD & Fire Safety Check", "Weekly (Pre-Cohort)", "100% of Workshop Bays", "Immediate bay lockout until repaired"],
                                ["Dual-Assessor Moderation", "Every Cohort", ">= 20% of Practical Exams", "Variance > 5% triggers assessor recalibration"],
                                ["Multimeter / Torque Audit", "Quarterly", "100% of Assessment Instruments", "Out-of-tolerance tool quarantined"],
                                ["QR Credential Evidence Audit", "Monthly", "100% of Issued SC-CERT Records", "Missing job sheet blocks certificate release"],
                            ],
                        },
                        "safety_and_traps": "GOVERNANCE TRAP: Issuing a Tier 2 or Tier 3 credential before uploading or archiving the signed practical rubric and job sheet.",
                        "diagram_or_visual_guide": "Refer to schematic: Moderation & QR Transcript Issuance.",
                        "visual_asset_path": "vocational/diagrams/practical_rubric_credential_audit.svg",
                        "visual_caption": "Dual-Assessor Spot Moderation, Evidence Capture, and SC-CERT / SC-TRN Governance.",
                        "real_life_scenario": "A donor funds 50 scholarship seats across two partner hubs. Blind 20% moderation detects one assessor scoring 12% higher than standard on commissioning; recalibration aligns both hubs before final certificates are issued.",
                        "practice_activity": "Perform a mock dual-assessor moderation review of two completed practical job sheets and calculate inter-rater variance.",
                        "checkpoint_questions": "What minimum percentage of practical exams must undergo dual-assessor moderation per cohort?",
                        "structured_quiz": [
                            {
                                "question": "What minimum percentage of practical assessments per cohort should undergo blind dual-assessor moderation?",
                                "options": ["2%", "5%", "20%", "100%"],
                                "answer_index": 2,
                                "explanation": "Blind dual-assessor moderation on at least 20% of practical exams detects grading drift early while remaining operationally scalable.",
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
                        "instructions": "Answer all workshop safety, rubric, and moderation scenarios accurately.",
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

        glossary_entries = [
            {
                "term": "LOTO",
                "full_expansion": "Lockout / Tagout",
                "topic_group": "safety",
                "definition": "Physical safety procedure ensuring hazardous electrical or mechanical energy sources are isolated and locked with a personal padlock before maintenance or trainee wiring.",
                "definition_fr": "Procédure de consignation garantissant l'isolement et le verrouillage des sources d'énergie dangereuses avant toute intervention.",
                "definition_es": "Procedimiento de bloqueo y etiquetado que garantiza el aislamiento físico de fuentes de energía peligrosas antes de intervenir.",
                "definition_pt": "Procedimento de bloqueio e etiquetagem que garante o isolamento físico de fontes de energia perigosas antes da manutenção.",
                "definition_sw": "Utaratibu wa kufunga na kuweka lebo kwenye vyanzo vya umeme hatari kabla ya mafunzo au matengenezo.",
                "definition_ar": "إجراء عزل وتأمين مصادر الطاقة الخطرة بقفل شخصي قبل بدء التدريب أو الصيانة.",
                "definition_ig": "Usoro ịkpọchi na ịtinye akara n'ebe ọkụ dị ize ndụ tupu a rụọ ọrụ ma ọ bụ kụzie ihe.",
                "field_application": "Every trainee must apply their own padlock before touching de-energized AC or high-current DC busbars.",
            },
            {
                "term": "Gate-0 Auto-Fail",
                "full_expansion": "Mandatory Safety Prerequisite Gate",
                "topic_group": "safety",
                "definition": "Assessment rule where any critical safety, polarity, or LOTO violation immediately halts a practical exam with a score of 0%, regardless of workmanship points.",
                "definition_fr": "Règle d'évaluation où toute violation critique de sécurité entraîne l'arrêt immédiat de l'examen pratique avec la note de 0 %.",
                "definition_es": "Regla de evaluación donde cualquier infracción crítica de seguridad detiene el examen práctico con calificación de 0%.",
                "definition_pt": "Regra de avaliação em que qualquer violação crítica de segurança interrompe o exame prático com nota 0%.",
                "definition_sw": "Kanuni ya mtihani ambapo kosa lolote kubwa la usalama husitisha mtihani wa vitendo mara moja na kutoa alama 0%.",
                "definition_ar": "قاعدة تقييم تؤدي فيها أي مخالفة جسيمة للسلامة إلى إيقاف الاختبار العملي فوراً ومنح درجة 0%.",
                "definition_ig": "Iwu ule ebe njehie nchekwa ọ bụla na-akwụsị ule ọrụ aka ozugbo ma nye akara 0%.",
                "field_application": "Prevents unsafe technicians from passing exams through cosmetic neatness alone.",
            },
            {
                "term": "Dual-Assessor Moderation",
                "full_expansion": "Blind Inter-Rater Quality Assurance Audit",
                "topic_group": "equipment",
                "definition": "Quality-assurance practice where a second certified assessor independently scores at least 20% of practical exams to verify grading consistency across hubs.",
                "definition_fr": "Audit qualité où un second évaluateur certifié note indépendamment au moins 20 % des examens pratiques pour garantir l'équité.",
                "definition_es": "Auditoría de calidad donde un segundo evaluador certificado califica de forma independiente al menos el 20% de los exámenes prácticos.",
                "definition_pt": "Auditoria de qualidade em que um segundo avaliador certificado pontua de forma independente pelo menos 20% dos exames práticos.",
                "definition_sw": "Ukaguzi wa ubora ambapo mkaguzi wa pili hupima angalau asilimia 20 ya mitihani ya vitendo ili kuhakikisha usawa.",
                "definition_ar": "مراجعة جودة يقوم فيها مقيم ثانٍ معتمد بتقييم 20% على الأقل من الاختبارات العملية لضمان توحيد المعايير.",
                "definition_ig": "Nyocha ogo ebe onye nyocha nke abụọ na-enyocha opekata mpe 20% nke ule ọrụ aka iji hụ na akara ziri ezi.",
                "field_application": "Score variances greater than 5% trigger joint calibration between instructors.",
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

        updated_roadmap = RoadmapCourse.objects.filter(
            slug="workshop-instructor-methodology-safety-supervision"
        ).update(
            linked_trade_course=created_courses["tier_1"],
            development_status="live",
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Seeded Tier 1-3 Workshop Instructor Methodology ({len(created_courses)} tiers), "
                f"{len(glossary_entries)} multilingual glossary terms, and linked {updated_roadmap} RoadmapCourse record(s)."
            )
        )