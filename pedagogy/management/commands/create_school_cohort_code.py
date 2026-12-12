import random
import re
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from pedagogy.models import SchoolCohortLicense


class Command(BaseCommand):
    help = "Creates or updates a School Cohort Access Code for institutional bulk school licensing."

    def add_arguments(self, parser):
        parser.add_argument("school_name", type=str, help="Official name of the partner school")
        parser.add_argument("--city", type=str, default="Owerri, Imo State, Nigeria", help="City and State")
        parser.add_argument("--tier", type=str, default="Standard School Campus License", help="License tier name")
        parser.add_argument("--seats", type=int, default=100, help="Maximum student & staff seats")
        parser.add_argument("--days", type=int, default=120, help="Validity duration in days (default: 120 days / 1 term)")
        parser.add_argument("--code", type=str, default="", help="Optional custom cohort code")

    def handle(self, *args, **options):
        school = options["school_name"].strip()
        city = options["city"].strip()
        tier = options["tier"].strip()
        seats = options["seats"]
        days = options["days"]
        custom_code = options["code"].strip().upper()

        if custom_code:
            code = custom_code
        else:
            prefix = re.sub(r"[^A-Z0-9]", "", school.upper())[:10] or "SCHOOL"
            code = f"{prefix}-{timezone.now().year}-{random.randint(1000, 9999)}"

        expires_on = timezone.localdate() + timedelta(days=days)
        obj, created = SchoolCohortLicense.objects.update_or_create(
            cohort_code=code,
            defaults={
                "school_name": school,
                "city_state": city,
                "tier_name": tier,
                "max_seats": seats,
                "expires_on": expires_on,
                "is_active": True,
            },
        )
        action = "Created" if created else "Updated"
        self.stdout.write(
            self.style.SUCCESS(
                f"{action} School Cohort License:\n"
                f"  School: {obj.school_name} ({obj.city_state})\n"
                f"  Cohort Code: {obj.cohort_code}\n"
                f"  Tier & Seats: {obj.tier_name} ({obj.max_seats} seats)\n"
                f"  Valid Until: {obj.expires_on}"
            )
        )
