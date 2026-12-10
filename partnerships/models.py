import uuid
# C:\hosting\skillscontinua_hosting\partnerships\models.py
from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class PartnerOrganization(models.Model):
    PARTNER_TYPE_CHOICES = [
        ("oem", "Equipment & Machinery Manufacturer (OEM)"),
        ("distributor", "Marketer, Importer & Regional Distributor"),
        ("donor", "Institutional Donor, Foundation & Gov TVET"),
        ("safety_body", "Safety, Health, Insurer & Hazard Regulator"),
        ("training_hub", "Physical Training Hub, Workshop & Polytechnic"),
        ("employer", "Employer, Fleet Operator & Trade Association"),
    ]

    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=220, unique=True)
    partner_type = models.CharField(max_length=30, choices=PARTNER_TYPE_CHOICES)
    country_or_region = models.CharField(max_length=120, default="Nigeria / West Africa")
    website = models.URLField(blank=True)
    logo_url = models.URLField(blank=True)
    description = models.TextField(blank=True)
    is_verified_active = models.BooleanField(default=True)
    impact_access_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    featured_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["featured_order", "name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:220]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_partner_type_display()})"


class RoadmapCourse(models.Model):
    PILLAR_CHOICES = [
        ("vocational", "Vocational & Trade"),
        ("cybergogy", "Cybergogy & Tech"),
        ("andragogy", "Andragogy & Business"),
        ("pedagogy", "Pedagogy"),
        ("heutagogy", "Heutagogy"),
    ]

    STATUS_CHOICES = [
        ("live", "Live & Enrolling"),
        ("priority_build", "Priority Build (Phase 1)"),
        ("seeking_sponsor", "In Development — Seeking Sponsor"),
    ]

    TOOL_COST_CHOICES = [
        ("low", "Low Startup Cost (Under ₦50,000)"),
        ("medium", "Medium Startup Cost (₦50,000 – ₦250,000)"),
        ("high", "Industrial / Hub Equipment (₦250,000+)"),
    ]

    pillar = models.CharField(max_length=30, choices=PILLAR_CHOICES, default="vocational")
    sub_category = models.CharField(
        max_length=120,
        help_text="e.g., Solar & Energy, Automotive & Marine, Electronics Repair, Security & Drones, Agro-Industry, Beauty",
    )
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    summary = models.TextField()
    trade_outcome = models.CharField(
        max_length=255,
        help_text="Job or enterprise outcome, e.g., Certified Solar Inverter Installer",
    )
    search_synonyms = models.TextField(
        blank=True,
        help_text="Local & industry synonyms, e.g., generator mechanic, genset repair, phone repair",
    )

    # Cataloging & Decision Filters
    tier_scope = models.CharField(
        max_length=80,
        default="Tier 1 Free Theory • Tier 2 Hub Practical • Tier 3 QR Credential",
    )
    duration_hours = models.PositiveIntegerField(default=12)
    is_free_tier = models.BooleanField(default=True)
    is_low_data_friendly = models.BooleanField(default=True)
    startup_tool_cost = models.CharField(
        max_length=20, choices=TOOL_COST_CHOICES, default="low"
    )
    startup_capital_estimate = models.CharField(
        max_length=100, default="Under ₦50,000"
    )
    languages_available = models.JSONField(
        default=list,
        help_text="List of active language codes, e.g. ['en', 'fr', 'es', 'pt', 'sw', 'ar', 'ig']",
    )
    native_reviewed_languages = models.JSONField(
        default=list,
        help_text="Languages reviewed by native technical speakers, e.g. ['en', 'ig']",
    )
    collection_tags = models.JSONField(
        default=list,
        help_text="Featured collection slugs, e.g. ['under-50k', 'solar-careers', 'new-operator']",
    )

    # Phased Execution & Institutional Sponsorship
    development_status = models.CharField(
        max_length=30, choices=STATUS_CHOICES, default="priority_build"
    )
    sponsorship_budget_ngn = models.PositiveIntegerField(
        default=1500000,
        help_text="One-page sponsorship budget in NGN (covers curriculum, OEM manual alignment, safety review & pilot cohort)",
    )
    sponsorship_budget_usd = models.PositiveIntegerField(
        default=1000,
        help_text="Equivalent sponsorship budget in USD",
    )
    sponsorship_deliverables = models.TextField(
        blank=True,
        help_text="What the sponsor receives: co-branded track, OEM tool slots, QR credential co-badge, pilot telemetry",
    )
    oem_manual_reference = models.CharField(
        max_length=255,
        blank=True,
        help_text="Reference OEM documentation or international standard (e.g., IEC 62446 / Bosch / Hikvision Spec)",
    )

    # Mandatory Safety & Hazard Layer
    safety_framework_summary = models.TextField(
        default="Mandatory Module: Workplace Hazards, PPE Selection, First Aid Response & Lockout/Tagout (LOTO) Isolation.",
    )
    requires_regulator_signoff = models.BooleanField(
        default=False,
        help_text="True for heavy plant, marine, aeronautics, high-voltage, and mini-hydro tracks",
    )
    safety_endorsed_by = models.ForeignKey(
        PartnerOrganization,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="safety_endorsed_courses",
    )
    lead_sponsor = models.ForeignKey(
        PartnerOrganization,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="sponsored_courses",
    )
    linked_trade_course = models.ForeignKey(
        "vocational.TradeCourse",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="roadmap_entries",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["development_status", "pillar", "sub_category", "title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)[:255]
        if not self.languages_available:
            self.languages_available = ["en", "fr", "es", "pt", "sw", "ar", "ig"]
        for f in self._meta.fields:
            if getattr(f, "max_length", None) and isinstance(getattr(self, f.name, None), str):
                val = getattr(self, f.name)
                if len(val) > f.max_length:
                    setattr(self, f.name, val[: f.max_length])
        super().save(*args, **kwargs)

    def __str__(self):
        return f"[{self.get_development_status_display()}] {self.title}"


class SponsoredEquipmentSlot(models.Model):
    SLOT_TYPE_CHOICES = [
        ("tool", "Hand & Bench Tool"),
        ("diagnostic", "Diagnostic & Testing Instrument"),
        ("machinery", "Plant, Turbine & Heavy Machinery"),
        ("ppe_safety", "PPE & Lockout Safety Kit"),
        ("starter_kit", "Graduate Business Starter Kit"),
    ]

    roadmap_course = models.ForeignKey(
        RoadmapCourse,
        on_delete=models.CASCADE,
        related_name="equipment_slots",
    )
    trade_course = models.ForeignKey(
        "vocational.TradeCourse",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="sponsored_equipment_slots",
    )
    slot_type = models.CharField(max_length=30, choices=SLOT_TYPE_CHOICES, default="tool")
    equipment_name = models.CharField(max_length=200)
    technical_spec = models.TextField(
        help_text="Model range, voltage/torque rating, or safety standard"
    )
    cost_tier = models.CharField(
        max_length=20, choices=RoadmapCourse.TOOL_COST_CHOICES, default="low"
    )
    estimated_price_display = models.CharField(
        max_length=80, blank=True, help_text="e.g., ₦18,000 – ₦25,000 / $15"
    )
    sponsor_brand = models.ForeignKey(
        PartnerOrganization,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="sponsored_equipment",
    )
    partner_outlet_url = models.URLField(
        blank=True, help_text="Authorized distributor or OEM product page"
    )
    datasheet_or_manual_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        sponsor = self.sponsor_brand.name if self.sponsor_brand else "Open Sponsor Slot"
        return f"{self.equipment_name} ({sponsor})"


class TrainingHub(models.Model):
    HUB_TYPE_CHOICES = [
        ("pilot_hub", "Flagship Pilot Hub"),
        ("workshop", "Partner Industrial Workshop"),
        ("polytechnic", "Polytechnic / Technical College Lab"),
        ("market_association", "Trade & Market Association Center"),
    ]

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    city = models.CharField(max_length=100)
    state_or_region = models.CharField(max_length=100)
    country = models.CharField(max_length=100, default="Nigeria")
    hub_type = models.CharField(max_length=30, choices=HUB_TYPE_CHOICES, default="pilot_hub")
    trades_supported = models.TextField(
        help_text="Trades assessed at this hub (Tier 2 practical verification)"
    )
    donated_equipment_list = models.TextField(
        blank=True,
        help_text="Demo kits, solar benches, diagnostic scanners, or machinery supplied by partners",
    )
    coordinator_name = models.CharField(max_length=150, blank=True)
    contact_phone = models.CharField(max_length=60, blank=True)
    learner_capacity = models.PositiveIntegerField(default=100)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:220]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} — {self.city}, {self.country}"


class DonorCohortVoucher(models.Model):
    TIER_CHOICES = [
        ("tier_2", "Tier 2 — Practical Hub Assessment"),
        ("tier_3", "Tier 3 — Full Mastery & QR Credential"),
    ]

    code = models.CharField(max_length=40, unique=True)
    funder = models.ForeignKey(
        PartnerOrganization,
        on_delete=models.CASCADE,
        related_name="funded_vouchers",
    )
    cohort_name = models.CharField(
        max_length=200, help_text="e.g., Abia Youth Solar & ICT 100-Learner Pilot Cohort"
    )
    target_region = models.CharField(max_length=120, default="Umuahia / South-East Nigeria")
    seats_funded = models.PositiveIntegerField(default=100)
    seats_used = models.PositiveIntegerField(default=0)
    tier_unlocked = models.CharField(max_length=20, choices=TIER_CHOICES, default="tier_2")
    expires_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def seats_remaining(self):
        return max(0, self.seats_funded - self.seats_used)

    def can_redeem(self):
        if not self.is_active or self.seats_remaining <= 0:
            return False
        if self.expires_at and timezone.now() > self.expires_at:
            return False
        return True

    def __str__(self):
        return f"{self.code} ({self.funder.name}: {self.seats_used}/{self.seats_funded} used)"


class PartnerInquiry(models.Model):
    CONTRIBUTION_CHOICES = [
        ("course_sponsorship", "Sponsor a Course Track (1-Page Budget)"),
        ("equipment_donation", "Donate Demo Equipment / Sponsor Tool Slots"),
        ("distributor_listing", "Authorized Distributor / Graduate Starter Kit"),
        ("donor_cohort_grant", "Fund a Learner Cohort (100+ Scholarships)"),
        ("safety_review", "Co-Review Safety & Hazard Modules"),
        ("physical_hub_host", "Host a Tier 2 Practical Assessment Hub"),
    ]

    organization_name = models.CharField(max_length=200)
    contact_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone_whatsapp = models.CharField(max_length=60, blank=True)
    partner_type = models.CharField(
        max_length=30, choices=PartnerOrganization.PARTNER_TYPE_CHOICES
    )
    contribution_model = models.CharField(
        max_length=30, choices=CONTRIBUTION_CHOICES, default="course_sponsorship"
    )
    target_course = models.ForeignKey(
        RoadmapCourse,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="inquiries",
    )
    budget_or_scope = models.CharField(
        max_length=150,
        blank=True,
        help_text="e.g., ₦1.5M Single Track, 100-Learner Cohort, or 10 Solar Demo Kits",
    )
    STATUS_CHOICES = [
        ("new", "New Proposal"),
        ("under_review", "Under Technical Review"),
        ("approved", "Approved & Active"),
        ("declined", "Declined / Deferred"),
    ]

    message = models.TextField()
    status = models.CharField(max_length=25, choices=STATUS_CHOICES, default="new")
    linked_organization = models.ForeignKey(
        PartnerOrganization,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="inquiries",
    )
    generated_voucher = models.ForeignKey(
        DonorCohortVoucher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="source_inquiries",
    )
    admin_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.organization_name} — {self.get_contribution_model_display()}"
        
class CourseStakeholderBlueprint(models.Model):
    """
    8-Stakeholder Enrichment Layer attached to every course so Operators, Maintenance,
    Safety, OEMs, Tool Makers, Marketers, Trainers, and Employers each get dedicated specs.
    """

    roadmap_course = models.OneToOneField(
        RoadmapCourse,
        on_delete=models.CASCADE,
        related_name="blueprint",
    )
    linked_trade_course = models.ForeignKey(
        "vocational.TradeCourse",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="stakeholder_blueprints",
    )

    # 1. Operators Track
    operator_daily_sop = models.TextField(
        help_text="Pre-start inspection, startup/shutdown sequence, and daily operator log checklist."
    )
    operator_operating_limits = models.TextField(
        help_text="Rated load, temperature, voltage, pressure, or duty-cycle limits to prevent misuse."
    )

    # 2. Maintenance & Diagnostics Track
    maintenance_preventive_schedule = models.TextField(
        help_text="Daily, weekly, monthly, and hourly preventive servicing intervals."
    )
    maintenance_diagnostic_workflow = models.TextField(
        help_text="Systematic fault-isolation steps, test points, and corrective repair tolerances."
    )

    # 3. Safety Department & Regulators
    safety_ppe_matrix = models.TextField(
        help_text="Required Personal Protective Equipment (voltage/impact/chemical/respiratory ratings)."
    )
    safety_loto_and_emergency = models.TextField(
        help_text="Lockout/Tagout (LOTO) energy isolation steps, hazard controls, and first-aid protocol."
    )

    # 4. Manufacturers (OEMs)
    oem_engineering_standards = models.TextField(
        help_text="Aligned international standards (IEC, ISO, SAE, FAO, CompTIA) and official OEM service manuals."
    )
    oem_warranty_and_co_branding = models.TextField(
        help_text="Warranty-preservation rules and OEM co-branding / demo-unit integration terms."
    )

    # 5. Tool Makers & Calibration
    toolmaker_instrument_specs = models.TextField(
        help_text="Required testing meters, diagnostic scanners, crimpers, and bench instrumentation specs."
    )
    toolmaker_calibration_rules = models.TextField(
        help_text="Instrument accuracy tolerances, zeroing/calibration checks, and tool care."
    )

    # 6. Marketers, Distributors & Supply Chain
    marketer_spare_parts_bom = models.TextField(
        help_text="Fast-moving spare parts, consumables, and replacement components bill of materials."
    )
    marketer_starter_kit_bundle = models.TextField(
        help_text="Recommended graduate startup toolkit tier and regional distributor fulfillment structure."
    )

    # 7. Trainers, Assessors & Physical Hubs
    trainer_hub_lab_requirements = models.TextField(
        help_text="Physical workshop bench setup, power/ventilation needs, and trainee-to-equipment ratio."
    )
    trainer_practical_grading_rubric = models.TextField(
        help_text="Objective Tier 2 hands-on practical exam checkpoints required before issuing QR credentials."
    )

    # 8. Employers & Quality Assurance
    employer_verified_kpis = models.TextField(
        help_text="Measurable workplace outcomes: downtime reduction, first-time fix rate, and safety compliance."
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"8-Stakeholder Blueprint: {self.roadmap_course.title}"