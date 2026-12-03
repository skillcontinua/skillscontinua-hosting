# C:\hosting\skillscontinua_hosting\cybergogy\translation.py
from modeltranslation.translator import register, TranslationOptions
from .models import CybergogicCourse


@register(CybergogicCourse)
class CybergogicCourseTranslationOptions(TranslationOptions):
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