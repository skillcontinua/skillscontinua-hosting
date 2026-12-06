# C:\hosting\skillscontinua_hosting\partnerships\admin.py
from django.contrib import admin
from .models import (
    CourseStakeholderBlueprint,
    DonorCohortVoucher,
    PartnerInquiry,
    PartnerOrganization,
    RoadmapCourse,
    SponsoredEquipmentSlot,
    TrainingHub,
)


class CourseStakeholderBlueprintInline(admin.StackedInline):
    model = CourseStakeholderBlueprint
    can_delete = False
    extra = 0


class SponsoredEquipmentInline(admin.TabularInline):
    model = SponsoredEquipmentSlot
    extra = 1


@admin.register(PartnerOrganization)
class PartnerOrganizationAdmin(admin.ModelAdmin):
    list_display = ("name", "partner_type", "country_or_region", "is_verified_active")
    list_filter = ("partner_type", "is_verified_active")
    search_fields = ("name", "country_or_region")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(RoadmapCourse)
class RoadmapCourseAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "pillar",
        "sub_category",
        "development_status",
        "startup_tool_cost",
        "sponsorship_budget_usd",
        "lead_sponsor",
    )
    list_filter = (
        "development_status",
        "pillar",
        "startup_tool_cost",
        "is_free_tier",
        "requires_regulator_signoff",
    )
    search_fields = ("title", "sub_category", "summary", "search_synonyms", "trade_outcome")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [CourseStakeholderBlueprintInline, SponsoredEquipmentInline]


@admin.register(TrainingHub)
class TrainingHubAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "country", "hub_type", "learner_capacity", "is_active")
    list_filter = ("hub_type", "country", "is_active")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(DonorCohortVoucher)
class DonorCohortVoucherAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "funder",
        "cohort_name",
        "seats_used",
        "seats_funded",
        "tier_unlocked",
        "is_active",
    )
    list_filter = ("tier_unlocked", "is_active")
    search_fields = ("code", "cohort_name", "funder__name")


@admin.register(PartnerInquiry)
class PartnerInquiryAdmin(admin.ModelAdmin):
    list_display = (
        "organization_name",
        "contact_name",
        "partner_type",
        "contribution_model",
        "target_course",
        "created_at",
    )
    list_filter = ("partner_type", "contribution_model")
    search_fields = ("organization_name", "contact_name", "email", "message")