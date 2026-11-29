# File path: C:\hosting\skillscontinua_hosting\commerce\models.py
"""
Monetization domain for SkillsContinua.

Contains:
  - PriceTier:  per-course, per-tier pricing (what Tier 2 / Tier 3 costs)
  - Enrollment: a user's paid/active enrollment record for a given course+tier

Payment gateway integration (Paystack/Flutterwave/Stripe) is deferred to a
later session. For now, an Enrollment is created/activated by staff via admin,
or by a management command for manually-confirmed payments.

Design notes:
  - PriceTier is a OneToOne-ish extension of TradeCourse, keyed on (course, tier)
    so you can price Solar Tier 2 differently from Electrical Tier 2.
  - Enrollment is the *single source of truth* for "this user has paid for this
    course at this tier." The vocational views gate on it, not on UserProgress.
  - UserProgress is left untouched; it remains about learning progress, not money.
"""
from django.conf import settings
from django.db import models
from django.utils import timezone

from vocational.models import TradeCourse


class PriceTier(models.Model):
    """
    NOTE (2026-11-29): This model is vocational-scoped (FK to TradeCourse).
    It is scheduled to be generalized to a GenericForeignKey (content_type +
    object_id) design in a follow-up session, so it can gate pedagogy,
    andragogy, heutagogy, cybergogy, village, and assessments — not just
    vocational courses.

    Do not wire this model into any app other than vocational until the
    generalization lands.

    Pricing for one (course, tier) pair.

    Example rows:
      Solar Installation, Tier 2, ₦5,000 NGN
      Solar Installation, Tier 3, ₦15,000 NGN
      Electrical Wiring, Tier 2, ₦4,000 NGN

    Tier 1 is free by convention (course.is_free_tier) — do not create PriceTier
    rows for Tier 1. If you do, they are ignored by the access gate.
    """

    TIER_CHOICES = TradeCourse.TIER_CHOICES
    CURRENCY_CHOICES = [
        ("NGN", "Nigerian Naira"),
        ("USD", "US Dollar"),
        ("EUR", "Euro"),
        ("GBP", "British Pound"),
        ("KES", "Kenyan Shilling"),
        ("GHS", "Ghanaian Cedi"),
    ]

    trade_course = models.ForeignKey(
        TradeCourse,
        related_name="price_tiers",
        on_delete=models.CASCADE,
    )
    tier = models.CharField(max_length=20, choices=TIER_CHOICES)
    price_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text="Set to 0 to indicate 'not yet priced' — access gate treats 0 as 'not purchasable'.",
    )
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default="NGN")
    is_active = models.BooleanField(
        default=True,
        help_text="Toggle off to temporarily hide purchase options for this tier.",
    )
    notes = models.TextField(
        blank=True,
        help_text="Internal notes: promo context, partnership pricing, etc.",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Price Tier"
        verbose_name_plural = "Price Tiers"
        unique_together = ("trade_course", "tier")
        ordering = ["trade_course__title", "tier"]

    def __str__(self):
        return f"{self.trade_course.title} — {self.get_tier_display()} — {self.price_amount} {self.currency}"


class Enrollment(models.Model):
    """
    NOTE (2026-11-29): This model is vocational-scoped (FK to TradeCourse).
    It is scheduled to be generalized to a GenericForeignKey (content_type +
    object_id) design in a follow-up session, so it can gate pedagogy,
    andragogy, heutagogy, cybergogy, village, and assessments — not just
    vocational courses.

    Do not wire this model into any app other than vocational until the
    generalization lands.

    A user's paid (or manually granted) enrollment in a specific course+tier.

    status transitions:
      pending  -> paid      (payment confirmed)
      pending  -> cancelled (payment abandoned or reversed)
      paid     -> refunded  (money returned)
      paid     -> expired   (subscription-style, if you ever add that)

    Only `status == "paid"` rows grant access. `pending` and `cancelled` do not.
    """

    STATUS_CHOICES = [
        ("pending", "Pending Payment"),
        ("paid", "Paid — Active"),
        ("cancelled", "Cancelled"),
        ("refunded", "Refunded"),
        ("expired", "Expired"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="enrollments",
        on_delete=models.CASCADE,
    )
    trade_course = models.ForeignKey(
        TradeCourse,
        related_name="enrollments",
        on_delete=models.CASCADE,
    )
    tier = models.CharField(max_length=20, choices=TradeCourse.TIER_CHOICES)

    # Payment record
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currency = models.CharField(max_length=3, default="NGN")
    payment_reference = models.CharField(
        max_length=120,
        blank=True,
        help_text="Gateway transaction reference (Paystack ref, Stripe intent ID, etc.)",
    )
    payment_gateway = models.CharField(
        max_length=30,
        blank=True,
        help_text="e.g. 'paystack', 'flutterwave', 'stripe', 'manual_staff_grant'",
    )

    # Lifecycle
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    granted_at = models.DateTimeField(
        null=True, blank=True,
        help_text="When access was granted (status -> paid)."
    )
    expires_at = models.DateTimeField(
        null=True, blank=True,
        help_text="Null = lifetime access. Set for subscription-style tiers.",
    )
    revoked_at = models.DateTimeField(
        null=True, blank=True,
        help_text="When access was revoked (refund/expiry). Null = not revoked.",
    )
    revocation_reason = models.TextField(blank=True)

    # Auditing
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Enrollment"
        verbose_name_plural = "Enrollments"
        # One active enrollment per (user, course, tier). Historical rows with
        # different statuses are allowed (e.g. a refunded + a later re-paid).
        unique_together = ("user", "trade_course", "tier")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} → {self.trade_course.title} [{self.get_tier_display()}] ({self.status})"

    @property
    def is_active(self) -> bool:
        """True iff this enrollment currently grants access."""
        if self.status != "paid":
            return False
        if self.revoked_at is not None:
            return False
        if self.expires_at is not None and self.expires_at <= timezone.now():
            return False
        return True

    def mark_paid(self, *, amount=None, currency=None, reference="", gateway="", expires_at=None):
        """Convenience helper — flips to paid with sensible defaults."""
        self.status = "paid"
        self.granted_at = timezone.now()
        self.revoked_at = None
        if amount is not None:
            self.amount_paid = amount
        if currency is not None:
            self.currency = currency
        if reference:
            self.payment_reference = reference
        if gateway:
            self.payment_gateway = gateway
        if expires_at is not None:
            self.expires_at = expires_at
        self.save()

    def mark_refunded(self, reason: str = ""):
        self.status = "refunded"
        self.revoked_at = timezone.now()
        self.revocation_reason = reason
        self.save()