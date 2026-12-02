# C:\hosting\skillscontinua_hosting\articulation\translation.py
from modeltranslation.translator import register, TranslationOptions
from .models import ArticulationCourse, ArticulationModule, ArticulationLesson


@register(ArticulationCourse)
class ArticulationCourseTranslationOptions(TranslationOptions):
    fields = (
        "title",
        "pillar",
        "description",
        "communication_focus",
        "credential_awarded",
        "required_tools",
        "safety_guidelines",
        "field_tips_summary",
        "course_glossary_overview",
    )


@register(ArticulationModule)
class ArticulationModuleTranslationOptions(TranslationOptions):
    fields = (
        "title",
        "summary",
    )


@register(ArticulationLesson)
class ArticulationLessonTranslationOptions(TranslationOptions):
    fields = (
        "title",
        "learning_objectives",
        "why_it_matters",
        "core_explanation",
        "step_by_step_guide",
        "safety_and_traps",
        "real_life_scenario",
        "practice_activity",
        "speaking_exercise",
        "reflection_prompt",
        "checkpoint_questions",
    )