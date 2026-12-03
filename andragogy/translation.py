# C:\hosting\skillscontinua_hosting\andragogy\translation.py
from modeltranslation.translator import register, TranslationOptions
from .models import AndragogicCourse


@register(AndragogicCourse)
class AndragogicCourseTranslationOptions(TranslationOptions):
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