import re
import uuid
from datetime import timedelta

from django.conf import settings
from django.contrib import admin, messages
from django.core.mail import send_mail
from django.utils import timezone
from django.utils.html import format_html
from django.utils.text import slugify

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
    list_display = ("name", "partner_type", "country_or_region", "is_verified_active", "telemetry_portal_link")
    list_filter = ("partner_type", "is_verified_active")
    search_fields = ("name", "country_or_region")
    readonly_fields = ("impact_access_token", "telemetry_portal_link")
    prepopulated_fields = {"slug": ("name",)}

    @admin.display(description="Impact Telemetry URL")
    def telemetry_portal_link(self, obj):
        if not obj or not obj.slug:
            return "-"
        url = f"/partners/impact/{obj.slug}/?token={obj.impact_access_token}"
        return format_html('<a href="{}" target="_blank">Open Donor / Employer Telemetry &rarr;</a>', url)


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


def _extract_seats_from_scope(scope_text: str, default: int = 100) -> int:
    if not scope_text:
        return default
    match = re.search(r"(\d{1,5})\s*(?:learner|seat|student|trainee|scholar)", scope_text, re.I)
    if match:
        val = int(match.group(1))
        if 5 <= val <= 50000:
            return val
    return default


@admin.register(PartnerInquiry)
class PartnerInquiryAdmin(admin.ModelAdmin):
    list_display = (
        "organization_name",
        "contact_name",
        "partner_type",
        "contribution_model",
        "status",
        "target_course",
        "generated_voucher",
        "created_at",
    )
    list_filter = ("status", "partner_type", "contribution_model")
    search_fields = ("organization_name", "contact_name", "email", "message")
    readonly_fields = ("created_at",)
    actions = ["approve_and_generate_voucher", "approve_and_bind_sponsor"]

    @admin.action(description="Approve proposal & generate 100-seat Donor Cohort Voucher")
    def approve_and_generate_voucher(self, request, queryset):
        created_count = 0
        for inquiry in queryset:
            org, _ = PartnerOrganization.objects.get_or_create(
                name=inquiry.organization_name,
                defaults={
                    "slug": slugify(inquiry.organization_name)[:220],
                    "partner_type": inquiry.partner_type,
                    "description": inquiry.message[:500],
                    "is_verified_active": True,
                },
            )
            voucher = inquiry.generated_voucher
            if not voucher:
                prefix = re.sub(r"[^A-Z0-9]", "", org.name.upper())[:6] or "GRANT"
                code = f"SC-{prefix}-{uuid.uuid4().hex[:6].upper()}"
                seats = _extract_seats_from_scope(inquiry.budget_or_scope, default=100)
                cohort_label = (
                    f"{org.name} — {inquiry.target_course.title}"
                    if inquiry.target_course
                    else f"{org.name} Global Skills Cohort"
                )[:200]
                voucher = DonorCohortVoucher.objects.create(
                    code=code,
                    funder=org,
                    cohort_name=cohort_label,
                    seats_funded=seats,
                    tier_unlocked="tier_2",
                    expires_at=timezone.now() + timedelta(days=365),
                    is_active=True,
                )
                created_count += 1

            inquiry.status = "approved"
            inquiry.linked_organization = org
            inquiry.generated_voucher = voucher
            inquiry.save(update_fields=["status", "linked_organization", "generated_voucher"])

            try:
                redeem_url = request.build_absolute_uri("/partners/redeem-voucher/")
                send_mail(
                    subject=f"[SkillsContinua] Scholarship Voucher Activated: {voucher.code}",
                    message=(
                        f"Hello {inquiry.contact_name},\n\n"
                        f"Your partnership grant for {org.name} has been approved.\n"
                        f"Cohort Voucher Code: {voucher.code}\n"
                        f"Seats Funded: {voucher.seats_funded}\n"
                        f"Learner Redemption Portal: {redeem_url}\n\n"
                        "Share this voucher code with your cohort learners so they can activate their seats immediately."
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[inquiry.email],
                    fail_silently=True,
                )
            except Exception:
                pass

        self.message_user(
            request,
            f"Approved {queryset.count()} inquiry(ies) and generated {created_count} new cohort voucher(s).",
            level=messages.SUCCESS,
        )

    @admin.action(description="Approve proposal & bind sponsor to Target Course + Equipment Slots")
    def approve_and_bind_sponsor(self, request, queryset):
        bound_courses = 0
        for inquiry in queryset:
            org, _ = PartnerOrganization.objects.get_or_create(
                name=inquiry.organization_name,
                defaults={
                    "slug": slugify(inquiry.organization_name)[:220],
                    "partner_type": inquiry.partner_type,
                    "description": inquiry.message[:500],
                    "is_verified_active": True,
                },
            )
            if inquiry.target_course:
                course = inquiry.target_course
                course.lead_sponsor = org
                if course.development_status == "seeking_sponsor":
                    course.development_status = "priority_build"
                course.save(update_fields=["lead_sponsor", "development_status"])
                course.equipment_slots.filter(sponsor_brand__isnull=True).update(sponsor_brand=org)
                bound_courses += 1

            inquiry.status = "approved"
            inquiry.linked_organization = org
            inquiry.save(update_fields=["status", "linked_organization"])

        self.message_user(
            request,
            f"Approved {queryset.count()} inquiry(ies) and bound sponsor badges across {bound_courses} course track(s).",
            level=messages.SUCCESS,
        )