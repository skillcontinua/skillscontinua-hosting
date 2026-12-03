from django.contrib import admin
from .models import (
    ArticulationCourse,
    ArticulationModule,
    ArticulationLesson,
    ArticulationPricingPlan,
    ArticulationEnrollment,
    ArticulationLessonProgress,
    ArticulationCertificate,
)

admin.site.register(ArticulationCourse)
admin.site.register(ArticulationModule)
admin.site.register(ArticulationLesson)


@admin.register(ArticulationPricingPlan)
class ArticulationPricingPlanAdmin(admin.ModelAdmin):
    list_display = ("name", "scope", "course", "price_ngn", "price_usd", "is_popular", "is_active")
    list_editable = ("price_ngn", "price_usd", "is_popular", "is_active")


@admin.register(ArticulationEnrollment)
class ArticulationEnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "gateway", "currency", "amount_paid", "status", "created_at")
    list_filter = ("status", "gateway", "currency")
    search_fields = ("user__username", "user__email", "reference")


@admin.register(ArticulationLessonProgress)
class ArticulationLessonProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "lesson", "completed", "self_rating", "completed_at")


@admin.register(ArticulationCertificate)
class ArticulationCertificateAdmin(admin.ModelAdmin):
    list_display = ("certificate_code", "user", "credential_title", "issued_at")
    search_fields = ("certificate_code", "user__username", "user__email")
