from django.contrib import admin

# Register your models here.

from .models import VisitorFeedback

@admin.register(VisitorFeedback)
class VisitorFeedbackAdmin(admin.ModelAdmin):
    list_display = ("created_at", "feedback_type", "rating", "visitor_name", "page_path", "language_code", "is_reviewed")
    list_filter = ("feedback_type", "is_reviewed", "language_code", "rating")
    search_fields = ("visitor_name", "visitor_email", "page_path", "message")
    list_editable = ("is_reviewed",)
