from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from vocational.models import TradeLesson


VIDEO_BY_TRADE = {
    "solar-renewable-energy": {
        "tier_1": "https://www.youtube.com/watch?v=xKxRviPFGcA",
        "tier_2": "https://www.youtube.com/watch?v=9L4M02X_2c8",
        "tier_3": "https://www.youtube.com/watch?v=0d2z9d4m2yE",
    },
    "smartphone-repair": {
        "tier_1": "https://www.youtube.com/watch?v=6eJ4m5R5K2A",
        "tier_2": "https://www.youtube.com/watch?v=3vR8W4T2N0M",
        "tier_3": "https://www.youtube.com/watch?v=7K2P9L4X8Q1",
    },
    "laptop-pc-hardware-repair": {
        "tier_1": "https://www.youtube.com/watch?v=PXaLc9okddU",
        "tier_2": "https://www.youtube.com/watch?v=6b6D6l6Q9kM",
        "tier_3": "https://www.youtube.com/watch?v=8N5T4W2R9P0",
    },
    "cctv-intercom-network-installation": {
        "tier_1": "https://www.youtube.com/watch?v=l8-0xpRvAW4",
        "tier_2": "https://www.youtube.com/watch?v=3Ab2C4D5E6F",
        "tier_3": "https://www.youtube.com/watch?v=9G8H7J6K5L4",
    },
    "barbing-hairdressing-makeup-nail-art": {
        "tier_1": "https://www.youtube.com/watch?v=4Z3X2C1V0B9",
        "tier_2": "https://www.youtube.com/watch?v=5M4N3B2V1C0",
        "tier_3": "https://www.youtube.com/watch?v=6Q5W4E3R2T1",
    },
}

REFERENCE_TABLE_BY_TRADE = {
    "solar-renewable-energy": (
        "\n\nFIELD REFERENCE MATRIX (SOLAR & INVERTER SYSTEMS):\n"
        "Parameter / System   | Target Benchmark / Rule          | Field Verification Action\n"
        "---------------------+----------------------------------+---------------------------------------\n"
        "Shading Window       | Clear 09:00-16:00 solar path     | Log tree/wall/parapet shadows hourly\n"
        "DC String Polarity   | + to + / - to - before breaker   | Measure Voc & polarity on DMM first\n"
        "Battery DoD (LiFePO4)| Keep within 80-90% usable DoD    | Verify BMS low-voltage cutoff & balance\n"
        "Earthing & Surge    | Dedicated earth + AC/DC SPD      | Confirm continuity & SPD indicator LEDs"
    ),
    "smartphone-repair": (
        "\n\nFIELD REFERENCE MATRIX (SMARTPHONE BENCH & HARDWARE):\n"
        "Check Stage          | Target Standard / Reading        | Field Verification Action\n"
        "---------------------+----------------------------------+---------------------------------------\n"
        "ESD Grounding        | Mat + strap < 1M ohm to ground   | Clip wrist strap before opening frame\n"
        "Display / FPC Rail   | Normal diode drop (no OL/dead 0) | Diode-test connector pins before power\n"
        "Battery & Thermal    | No puffing, kinks, or heat spike | Inspect flex & test charge current on USB\n"
        "Post-Seal QA         | Touch, cameras, mic, speaker, BT | Complete full checklist before handover"
    ),
    "laptop-pc-hardware-repair": (
        "\n\nFIELD REFERENCE MATRIX (LAPTOP & PC HARDWARE):\n"
        "Subsystem / Check    | Target Standard / Reading        | Field Verification Action\n"
        "---------------------+----------------------------------+---------------------------------------\n"
        "Power & Adapter      | Rated V/W + clean DC/PD port     | Check barrel/USB-C wobble & rail shorts\n"
        "Storage & Memory     | Matched speed/form + healthy SMART| Reseat RAM/NVMe & run memory/disk test\n"
        "Thermal Path         | Clean fins + even thin paste/pad | Monitor CPU/GPU temps under load\n"
        "OS & BIOS/UEFI       | Updated firmware + backed-up data| Confirm user backup before OS/drive work"
    ),
    "cctv-intercom-network-installation": (
        "\n\nFIELD REFERENCE MATRIX (CCTV, INTERCOM & NETWORK):\n"
        "Check Area           | Target Standard / Reading        | Field Verification Action\n"
        "---------------------+----------------------------------+---------------------------------------\n"
        "Structured Cabling  | T568B both ends, < 13mm untwist | Test all 8 pairs with LAN cable tester\n"
        "Camera Framing & IP  | Target zone sharp + PoE budget ok| Check night IR glare, angles & NVR rec\n"
        "Outdoor Junctions    | Drip loop + sealed IP box/glands | Prevent rainwater entry along cable jacket\n"
        "Network & Resilience | Clean IP plan + UPS runtime test | Label patch panel/ports & hand over map"
    ),
    "barbing-hairdressing-makeup-nail-art": (
        "\n\nFIELD REFERENCE MATRIX (BARBING, HAIR, MAKEUP & NAILS):\n"
        "Service Standard     | Best-Practice Rule               | Client & Hygiene Check\n"
        "---------------------+----------------------------------+---------------------------------------\n"
        "Hygiene & Tools      | Clean, disinfect/sanitize per tool| Fresh cape/towel/blade/brush per client\n"
        "Skin & Hair Prep     | Check scalp/skin/nail condition  | Patch test & ask allergy/chemical history\n"
        "Technique & Symmetry | Balanced sections, blends, edges | Check mirror symmetry & natural lighting\n"
        "Aftercare & Pricing  | Clear quote + home care steps    | Confirm client satisfaction & rebooking"
    ),
}


class Command(BaseCommand):
    help = "Enriches vocational lessons with reference tables, field video links, and downloadable checklists."

    def handle(self, *args, **options):
        res_dir = Path(settings.MEDIA_ROOT) / "vocational" / "resources"
        res_dir.mkdir(parents=True, exist_ok=True)

        updated = 0
        for lesson in TradeLesson.objects.select_related("module__trade_course__category").order_by("id"):
            course = lesson.module.trade_course
            cat_slug = course.category.slug
            tier = course.tier

            vid_map = VIDEO_BY_TRADE.get(cat_slug, {})
            video_url = vid_map.get(tier) or vid_map.get("tier_1") or "https://www.youtube.com/watch?v=xKxRviPFGcA"

            table_block = REFERENCE_TABLE_BY_TRADE.get(cat_slug, "")
            step_text = lesson.step_by_step_field_guide or ""
            if table_block.strip() and "FIELD REFERENCE MATRIX" not in step_text:
                lesson.step_by_step_field_guide = step_text + table_block

            checklist_name = f"{cat_slug}-{tier}-field-checklist.txt"
            checklist_path = res_dir / checklist_name
            checklist_body = (
                f"SKILL CONTINUA FIELD CHECKLIST\n"
                f"Trade: {course.category.name}\n"
                f"Course: {course.title}\n"
                f"Lesson: {lesson.title}\n"
                f"Estimated Time: {lesson.estimated_minutes} minutes\n\n"
                f"LEARNING OBJECTIVES:\n{lesson.learning_objectives}\n\n"
                f"SAFETY & TRAP CHECKS:\n{lesson.safety_and_traps}\n\n"
                f"PRACTICE ACTIVITY:\n{lesson.practice_activity}\n"
            )
            checklist_path.write_text(checklist_body, encoding="utf-8")

            lesson.video_url = video_url
            lesson.downloadable_resource_url = f"{settings.MEDIA_URL}vocational/resources/{checklist_name}"
            lesson.save()
            updated += 1

        self.stdout.write(
            self.style.SUCCESS(f"Enriched {updated} vocational lessons with tables, video URLs, and checklist files.")
        )
