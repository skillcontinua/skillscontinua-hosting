# C:\hosting\skillscontinua_hosting\heutagogy\translation.py
from modeltranslation.translator import register, TranslationOptions
from .models import HeutagogicCourse


@register(HeutagogicCourse)
class HeutagogicCourseTranslationOptions(TranslationOptions):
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