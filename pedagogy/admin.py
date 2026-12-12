from django.contrib import admin
from .models import PedagogicCourse, PedagogicModule, PedagogicLesson, SchoolCohortLicense


@admin.register(SchoolCohortLicense)
class SchoolCohortLicenseAdmin(admin.ModelAdmin):
    list_display = ("school_name", "cohort_code", "tier_name", "seats_used", "max_seats", "expires_on", "is_active")
    list_filter = ("is_active", "tier_name")
    search_fields = ("school_name", "cohort_code", "city_state")
    filter_horizontal = ("redeemed_users",)


admin.site.register(PedagogicCourse)
admin.site.register(PedagogicModule)
admin.site.register(PedagogicLesson)
