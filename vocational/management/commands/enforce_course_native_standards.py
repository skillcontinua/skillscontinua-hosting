from django.core.management.base import BaseCommand
from django.db import transaction

from vocational.models import (
    TradeCourse,
    TradeGlossaryTerm,
    TradeLesson,
    TradeModule,
)


class Command(BaseCommand):
    help = "Audit every TradeCourse on SkillsContinua to ensure course-native Safety Standards, 7-language Glossary terms, and Native Tool Usage Mastery lessons."

    @transaction.atomic
    def handle(self, *args, **options):
        updated_courses = 0
        created_tool_lessons = 0
        created_glossaries = 0

        for course in TradeCourse.objects.select_related("category").all():
            changed = False

            if not (course.safety_guidelines or "").strip():
                course.safety_guidelines = (
                    f"COURSE-NATIVE SAFETY STANDARD ({course.title}): "
                    "1) Verify personal protective equipment (PPE), workspace isolation/LOTO, and hazard clearance before energizing any equipment. "
                    "2) Follow OEM torque, voltage, pressure, and thermal operating limits strictly. "
                    "3) Stop work immediately and log any defect or unsafe condition."
                )
                changed = True

            if not (course.required_tools or "").strip():
                course.required_tools = "Calibrated Digital Multimeter, Insulated Hand Tool Set, PPE Safety Kit, OEM Service & Inspection Logbook."
                changed = True

            if not (course.course_glossary_overview or "").strip():
                course.course_glossary_overview = (
                    f"Native 7-language technical terminology, safety protocols, and instrument calibration vocabulary for {course.title}."
                )
                changed = True

            if changed:
                course.save()
                updated_courses += 1

            # Ensure every course has at least 2 course-native 7-language glossary entries
            if not TradeGlossaryTerm.objects.filter(course=course).exists():
                base_terms = [
                    (
                        f"{course.category.name[:32]} Safety Lockout",
                        "Course-Native Hazard & Energy Isolation Standard",
                        "safety",
                        f"Mandatory pre-task verification of PPE, mechanical/electrical energy isolation, and safe operating limits specific to {course.title}.",
                        f"Vérification obligatoire des EPI, de la consignation et des limites de sécurité propres à {course.title}.",
                        f"Verificación obligatoria de EPP, bloqueo de energía y límites de seguridad propios de {course.title}.",
                        f"Verificação obrigatória de EPI, bloqueio de energia e limites de segurança próprios de {course.title}.",
                        f"Ukaguzi wa lazima wa vifaa vya kinga (PPE) na usalama mahususi kwa {course.title}.",
                        f"التحقق الإلزامي من معدات الوقاية الشخصية وعزل الطاقة وحدود السلامة الخاصة بدورة {course.title}.",
                        f"Nnyocha iwu nke ngwa nchekwa (PPE) na oke nchekwa pụrụ iche maka {course.title}.",
                        "Executed prior to every practical lab or field task.",
                    ),
                    (
                        f"{course.category.name[:32]} Tool Calibration",
                        "Native Instrument Setup & Zero-Error Verification",
                        "tools",
                        f"Pre-use inspection, zeroing, and range verification of native tools ({course.required_tools[:120]}) before taking live measurements.",
                        f"Inspection avant utilisation et étalonnage des outils natifs ({course.required_tools[:100]}).",
                        f"Inspección previa y calibración de las herramientas nativas ({course.required_tools[:100]}).",
                        f"Inspeção prévia e calibração das ferramentas nativas ({course.required_tools[:100]}).",
                        f"Ukaguzi na urekebishaji wa vifaa asili vya kozi kabla ya kupima.",
                        f"فحص ومعايرة الأدوات الأصلية للدورة قبل أخذ أي قياسات ميدانية.",
                        f"Nnyocha na nhazi ngwa ọrụ nke ọmụmụ a tupu ịmalite ọrụ.",
                        "Prevents false diagnostic readings and tool damage.",
                    ),
                ]
                for idx, item in enumerate(base_terms, start=1):
                    term, exp, grp, d_en, d_fr, d_es, d_pt, d_sw, d_ar, d_ig, f_app = item
                    TradeGlossaryTerm.objects.update_or_create(
                        course=course,
                        term=term,
                        defaults={
                            "category": course.category,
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
                            "order": idx,
                        },
                    )
                    created_glossaries += 1

            # Ensure Module 1 of every course includes a dedicated Native Tool Usage & Safety Mastery lesson
            first_mod = TradeModule.objects.filter(trade_course=course).order_by("order").first()
            if first_mod and not TradeLesson.objects.filter(
                module=first_mod, title__icontains="Native Tool Usage"
            ).exists():
                next_order = (
                    TradeLesson.objects.filter(module=first_mod)
                    .order_by("-order")
                    .values_list("order", flat=True)
                    .first()
                    or 1
                ) + 1
                tools_list = [t.strip() for t in (course.required_tools or "").split(",") if t.strip()]
                steps = [
                    "1. COURSE-NATIVE SAFETY GATE: Review and sign off the course-specific safety rules and don required PPE before handling any tool.",
                ]
                for idx_t, tool_name in enumerate(tools_list[:7], start=2):
                    steps.append(
                        f"{idx_t}. NATIVE TOOL MASTERY — {tool_name.upper()}: Inspect condition/calibration, select proper operating range, execute safe measurement/application, and clean/store after use."
                    )
                steps.append(
                    f"{len(steps) + 1}. POST-TASK VERIFICATION & LOGGING: Record all tool readings in the course logbook and review native 7-language glossary terms."
                )

                TradeLesson.objects.create(
                    module=first_mod,
                    order=next_order,
                    title=f"Native Tool Usage & Course-Specific Safety Mastery — {course.title[:60]}",
                    is_free_preview=course.is_free_tier,
                    estimated_minutes=40,
                    learning_objectives=(
                        f"1. Apply the course-native safety standard for {course.title}.\n"
                        "2. Set up, calibrate, and safely operate every native tool required by this course.\n"
                        "3. Master native technical terminology in all 7 platform languages."
                    ),
                    why_it_matters="Competent practitioners never guess with unfamiliar instruments—mastering native tool setup, safety limits, and local-language terminology eliminates rework and workplace injuries.",
                    core_explanation=f"REQUIRED NATIVE TOOLKIT FOR THIS COURSE:\n{course.required_tools}\n\nCOURSE-NATIVE SAFETY STANDARD:\n{course.safety_guidelines}",
                    step_by_step_field_guide="\n".join(steps),
                    safety_and_traps=course.safety_guidelines,
                    real_life_scenario=f"Before starting live practical work in {course.title}, the technician inspects every native tool, verifies calibration and safety boundaries, and logs baseline readings.",
                    practice_activity="Demonstrate safe setup, calibration, and operation of each native tool in the course toolkit.",
                    checkpoint_questions="1) What pre-use safety and calibration check is required for each native tool in this course? 2) What is the primary course-native safety rule?",
                )
                created_tool_lessons += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Audited all TradeCourses ({updated_courses} courses updated, "
                f"{created_glossaries} 7-language glossary terms added, "
                f"{created_tool_lessons} Native Tool Usage & Safety Mastery lessons added)."
            )
        )