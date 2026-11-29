# File path: C:\hosting\skillscontinua_hosting\commerce\admin.py
from django.contrib import admin
from django.utils.html import format_html

from .models import PriceTier, Enrollment


@admin.register(PriceTier)
class PriceTierAdmin(admin.ModelAdmin):
    list_display = ("trade_course", "tier", "price_display", "is_active", "updated_at")
    list_filter = ("tier", "currency", "is_active")
    search_fields = ("trade_course__title", "notes")
    list_select_related = ("trade_course",)

    def price_display(self, obj):
        return f"{obj.price_amount} {obj.currency}"
    price_display.short_description = "Price"


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        "user", "trade_course", "tier", "status", "amount_display",
        "gateway_display", "granted_at", "is_active_display",
    )
    list_filter = ("status", "tier", "currency", "payment_gateway")
    search_fields = ("user__username", "user__email", "trade_course__title", "payment_reference")
    readonly_fields = ("created_at", "updated_at", "granted_at", "revoked_at")
    list_select_related = ("user", "trade_course")
    date_hierarchy = "created_at"

    actions = ["action_mark_paid", "action_mark_cancelled", "action_mark_refunded"]

    def amount_display(self, obj):
        return f"{obj.amount_paid} {obj.currency}"
    amount_display.short_description = "Amount"

    def gateway_display(self, obj):
        return obj.payment_gateway or "—"
    gateway_display.short_description = "Gateway"

    def is_active_display(self, obj):
        if obj.is_active:
            return format_html('<span style="color:#0a0;font-weight:bold;">ACTIVE</span>')
        return format_html('<span style="color:#c00;">inactive</span>')
    is_active_display.short_description = "Access"

    @admin.action(description="Mark selected enrollments as PAID (manual grant)")
    def action_mark_paid(self, request, queryset):
        updated = 0
        for e in queryset:
            if e.status != "paid":
                e.mark_paid(
                    reference=e.payment_reference or f"manual-{e.id}",
                    gateway=e.payment_gateway or "manual_staff_grant",
                )
                updated += 1
        self.message_user(request, f"{updated} enrollment(s) marked paid.")

    @admin.action(description="Mark selected enrollments as CANCELLED")
    def action_mark_cancelled(self, request, queryset):
        updated = queryset.update(status="cancelled")
        self.message_user(request, f"{updated} enrollment(s) cancelled.")

    @admin.action(description="Mark selected enrollments as REFUNDED")
    def action_mark_refunded(self, request, queryset):
        updated = 0
        for e in queryset:
            e.mark_refunded(reason="Marked refunded via admin")
            updated += 1
        self.message_user(request, f"{updated} enrollment(s) refunded.")