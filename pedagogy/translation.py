# C:\hosting\skillscontinua_hosting\pedagogy\translation.py
from modeltranslation.translator import register, TranslationOptions
from .models import PedagogicCourse


@register(PedagogicCourse)
class PedagogicCourseTranslationOptions(TranslationOptions):
    fields = (
        "title",
        "pillar",
        "description",
        "credential_awarded",
        "required_tools",
        "safety_guidelines",
        "field_tips_summary",
        "course_glossary_overview",
    )