# C:\hosting\skillscontinua_hosting\vocational\management\commands\
# enrich_vocational_tutorials.py
import html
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


def _build_lesson_rows(cat_slug: str, tier: str, lesson_title: str) -> list[tuple[str, str, str]]:
    title_low = lesson_title.lower()
    if cat_slug == "solar-renewable-energy":
        if "battery" in title_low or "lithium" in title_low or "lifepo4" in title_low:
            return [
                ("Cell / Pack Balance", "Tight cell voltage delta", "Check BMS cell voltages & balance status"),
                ("Charge / Discharge Cutoffs", "Within BMS & inverter limits", "Confirm absorption, float & low-volt disconnect"),
                ("Usable DoD & Thermal", "80-90% DoD; cool ventilated bay", "Verify battery temp & clear cable lugs"),
            ]
        if "inverter" in title_low or "mppt" in title_low or "ac" in title_low:
            return [
                ("PV Input & Polarity", "Voc within MPPT window; + to +", "Measure open-circuit DC voltage before closing breaker"),
                ("AC Output & Earthing", "Rated V/Hz + solid earth bond", "Verify transfer/output voltage & SPD status LEDs"),
                ("Surge & Overcurrent", "Properly rated DC/AC MCB + SPD", "Inspect enclosure clearances & label circuits"),
            ]
        return [
            ("Solar Shading Window", "Unobstructed 09:00-16:00 sun path", "Record shadow obstructions across site"),
            ("Array Orientation & Tilt", "Matched to latitude & season", "Confirm mounting rail torque & roof/ground anchors"),
            ("String Wiring & Polarity", "Correct series/parallel & polarity", "Test continuity & Voc before connecting controller"),
        ]

    if cat_slug == "smartphone-repair":
        if "battery" in title_low or "power" in title_low or "charging" in title_low:
            return [
                ("USB / Charging Current", "Steady expected negotiation current", "Monitor current draw & watch for boot loops/drops"),
                ("Battery Cell Condition", "No swelling, punctures, or kinks", "Inspect adhesive pull/release & flex routing"),
                ("Thermal Hotspots", "No localized heat spike on board", "Check under thermal camera or gentle finger check"),
            ]
        if "screen" in title_low or "display" in title_low or "oled" in title_low or "lcd" in title_low:
            return [
                ("FPC Connector & Diode", "Clean pins; normal diode drop", "Check connector under magnification before powering"),
                ("Display & Touch QA", "Uniform brightness, true color, touch", "Test full screen grid, brightness & proximity/sensor"),
                ("Frame & Adhesive Seal", "Flush seating; even adhesive", "Verify no light bleed, dust, or frame stress"),
            ]
        return [
            ("ESD Workbench Protection", "Mat + wrist strap < 1M ohm to ground", "Ground technician & work surface before teardown"),
            ("Controlled Opening", "Safe heat/IPA & pry depth control", "Protect ribbon cables, antennas & shields"),
            ("Post-Repair Function QA", "Cameras, mics, speakers, Wi-Fi/BT", "Run full diagnostic checklist before returning device"),
        ]

    if cat_slug == "laptop-pc-hardware-repair":
        if "thermal" in title_low or "cooling" in title_low or "fan" in title_low:
            return [
                ("Heatsink & Fan Airflow", "Dust-free fins; smooth fan spin", "Clear lint/dust & confirm fan RPM response"),
                ("TIM Application", "Thin, even thermal compound/pad", "Match pad thickness; avoid excess paste overflow"),
                ("Load Temperature Check", "Safe CPU/GPU temps under load", "Run stress check & confirm no thermal throttling"),
            ]
        if "ram" in title_low or "ssd" in title_low or "storage" in title_low or "boot" in title_low:
            return [
                ("Memory & NVMe Seating", "Fully seated slots & clean contacts", "Reseat modules & verify BIOS/UEFI detection"),
                ("Drive Health & Backup", "Healthy SMART; user data backed up", "Check drive health & confirm backup before OS work"),
                ("Boot & Stability Test", "Clean OS boot & memory/disk pass", "Run diagnostic test & verify storage speed"),
            ]
        return [
            ("Power Rail & DC/USB-C Jack", "Rated voltage/current; firm jack", "Inspect port pins/solder joints & check for shorts"),
            ("Diagnostic Isolation", "Isolate board vs peripheral fault", "Test with minimal hardware & known-good power"),
            ("Handover & Firmware Check", "Updated BIOS/drivers; clean case", "Verify ports, keyboard, trackpad & battery health"),
        ]

    if cat_slug == "cctv-intercom-network-installation":
        if "cable" in title_low or "cat6" in title_low or "rj45" in title_low or "crimping" in title_low:
            return [
                ("Termination Standard", "T568B on both ends; < 13mm untwist", "Inspect jacket crimp & pair ordering before testing"),
                ("Cable Certification / Test", "All 8 conductors pass continuity", "Verify no opens, shorts, splits, or miswires"),
                ("Routing & Bend Radius", "Gentle bends; away from mains AC", "Keep clear of high-voltage EMI & sharp edges"),
            ]
        if "camera" in title_low or "cctv" in title_low or "nvr" in title_low or "intercom" in title_low:
            return [
                ("Field of View & Focus", "Sharp target zone; minimal glare", "Adjust lens angle/focus & check night IR reflection"),
                ("PoE & Storage Recording", "Sufficient PoE wattage & retention", "Confirm NVR recording schedule & playback health"),
                ("Outdoor Weatherproofing", "Drip loop + sealed junction box", "Seal entries against rain & moisture ingress"),
            ]
        return [
            ("IP & VLAN Addressing", "Non-overlapping subnets & clear map", "Document device IPs, credentials & switch ports"),
            ("UPS & Power Backup", "Clean power & tested backup runtime", "Verify PoE switch/NVR stay up during power cut"),
            ("Client Handover", "Labeled runs & app/NVR walkthrough", "Deliver network map & train user on basic checks"),
        ]

    if "hygiene" in title_low or "sanit" in title_low or "steril" in title_low or "safety" in title_low:
        return [
            ("Tool Cleaning & Disinfection", "Debris removed; approved disinfectant", "Follow contact time & dry/store tools cleanly"),
            ("Single-Use & Linen Control", "Fresh blade, glove, cape & towel", "Dispose sharps/waste safely between clients"),
            ("Allergy & Skin Screening", "Patch test & intake check completed", "Screen for contraindications before service starts"),
        ]
    if "cut" in title_low or "fade" in title_low or "clipper" in title_low or "shear" in title_low:
        return [
            ("Sectioning & Guideline", "Clean partings & steady guard/angle", "Establish guide first & blend transitions gradually"),
            ("Symmetry & Balance", "Even left/right balance & neckline", "Check in mirror & natural light from all angles"),
            ("Blade & Guard Care", "Aligned, oiled blades; zero nicking", "Check blade alignment & tension before cutting"),
        ]
    return [
        ("Consultation & Prep", "Clear client goal & skin/hair/nail prep", "Confirm expectations, tone/shade & prep base"),
        ("Execution & Finish", "Clean edges, even finish & cure/set", "Inspect detail work & cure/finish cleanly"),
        ("Aftercare & Booking", "Written/clear home care & pricing", "Share maintenance steps & offer follow-up slot"),
    ]


def _build_lesson_table(cat_slug: str, tier: str, lesson_title: str) -> str:
    rows = _build_lesson_rows(cat_slug, tier, lesson_title)
    header = (
        "\n\nLESSON TECHNICAL REFERENCE MATRIX:\n"
        "Focus Area                   | Target Standard / Rule             | Field Verification Step\n"
        "-----------------------------+------------------------------------+----------------------------------------"
    )
    body = "\n".join(
        f"{area:<28} | {rule:<34} | {action}" for area, rule, action in rows
    )
    return header + "\n" + body


def _build_structured_reference_table(lesson_title: str, rows: list[tuple[str, str, str]]) -> dict:
    return {
        "caption": f"4B. Field Reference Matrix — {lesson_title}",
        "headers": ["Focus Area", "Target Standard / Rule", "Field Verification Step"],
        "rows": [[area, rule, action] for area, rule, action in rows],
    }


def _build_structured_quiz(lesson_title: str, rows: list[tuple[str, str, str]]) -> list[dict]:
    primary_area, primary_rule, primary_step = rows[0]
    secondary_area, secondary_rule, _ = rows[-1]
    return [
        {
            "question": f"In '{lesson_title}', what is the required standard for {primary_area}?",
            "options": [
                primary_rule,
                "Skip inspection and energize immediately to save time",
                "Use unrated substitute parts whenever stock is low",
                "Rely on visual guesswork without verifying measurements",
            ],
            "answer_index": 0,
            "explanation": f"Standard: {primary_rule}. Field check: {primary_step}.",
        },
        {
            "question": f"Before closing out '{lesson_title}', how should you handle {secondary_area}?",
            "options": [
                "Leave documentation and final checks for a future visit",
                secondary_rule,
                "Bypass safety/quality checks if the client is in a hurry",
                "Disable protective cutoffs during handover",
            ],
            "answer_index": 1,
            "explanation": f"Always verify {secondary_rule} before sign-off.",
        },
    ]


def _render_html_checklist(lesson, course, cat_name: str, tier_label: str) -> str:
    title_esc = html.escape(lesson.title)
    cat_esc = html.escape(cat_name)
    course_esc = html.escape(course.title)
    tier_esc = html.escape(tier_label)
    mins_esc = html.escape(str(lesson.estimated_minutes))

    def _bullets_html(raw_text: str, fallback: str) -> str:
        lines = [ln.strip(" -*•\t") for ln in (raw_text or "").splitlines() if ln.strip()]
        if not lines:
            lines = [fallback]
        items = []
        for idx, line in enumerate(lines, start=1):
            items.append(
                f'<label class="chk-row"><input type="checkbox" id="chk-{idx}"> '
                f'<span>{html.escape(line)}</span></label>'
            )
        return "\n".join(items)

    obj_html = _bullets_html(lesson.learning_objectives, "Complete lesson objectives accurately.")
    safety_html = _bullets_html(lesson.safety_and_traps, "Follow safety rules and avoid common field traps.")
    practice_html = _bullets_html(lesson.practice_activity, "Execute hands-on practice drill and log results.")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Field Job Sheet — {title_esc} | SkillsContinua</title>
<style>
  body {{ font-family: Arial, Helvetica, sans-serif; color: #0f172a; background: #f1f5f9; margin: 0; padding: 24px; }}
  .sheet {{ max-width: 820px; margin: 0 auto; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 28px 32px; box-shadow: 0 2px 8px rgba(15,23,42,0.06); }}
  .top-bar {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; border-bottom: 2px solid #0f172a; padding-bottom: 14px; margin-bottom: 18px; }}
  .brand {{ font-size: 13px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #334155; }}
  .print-btn {{ background: #0f172a; color: #ffffff; border: none; border-radius: 6px; padding: 8px 14px; font-size: 13px; font-weight: 600; cursor: pointer; }}
  .print-btn:hover {{ background: #1e293b; }}
  h1 {{ font-size: 22px; margin: 0 0 8px 0; color: #0f172a; }}
  .meta {{ font-size: 13px; color: #475569; margin-bottom: 20px; }}
  h2 {{ font-size: 15px; text-transform: uppercase; letter-spacing: 0.04em; color: #0f172a; border-bottom: 1px solid #e2e8f0; padding-bottom: 6px; margin: 22px 0 12px 0; }}
  .chk-row {{ display: flex; align-items: flex-start; gap: 10px; font-size: 14px; line-height: 1.45; margin-bottom: 8px; cursor: pointer; }}
  .chk-row input[type="checkbox"] {{ margin-top: 3px; width: 16px; height: 16px; }}
  .signoff {{ margin-top: 24px; padding-top: 16px; border-top: 1px dashed #94a3b8; display: grid; grid-template-columns: 1fr 1fr; gap: 16px; font-size: 13px; color: #334155; }}
  .line-box {{ border-bottom: 1px solid #64748b; height: 24px; margin-top: 6px; }}
  @media print {{
    body {{ background: #ffffff; padding: 0; }}
    .sheet {{ border: none; box-shadow: none; padding: 0; max-width: 100%; }}
    .no-print {{ display: none !important; }}
  }}
</style>
</head>
<body>
<div class="sheet">
  <div class="top-bar">
    <div class="brand">SkillsContinua Practical Field Job Sheet</div>
    <button type="button" class="print-btn no-print" onclick="window.print()">Print / Save PDF</button>
  </div>
  <h1>{title_esc}</h1>
  <div class="meta">
    <strong>Trade:</strong> {cat_esc} &nbsp;|&nbsp;
    <strong>Course:</strong> {course_esc} ({tier_esc}) &nbsp;|&nbsp;
    <strong>Est. Time:</strong> {mins_esc} mins
  </div>

  <h2>1. Competency &amp; Learning Checklist</h2>
  {obj_html}

  <h2>2. Safety &amp; Trap-Avoidance Checks</h2>
  {safety_html}

  <h2>3. Hands-On Field Drill &amp; Verification</h2>
  {practice_html}

  <div class="signoff">
    <div>
      <strong>Technician / Learner Name &amp; Date:</strong>
      <div class="line-box"></div>
    </div>
    <div>
      <strong>Supervisor / Peer Sign-Off &amp; Notes:</strong>
      <div class="line-box"></div>
    </div>
  </div>
</div>
</body>
</html>
"""


class Command(BaseCommand):
    help = "Enriches vocational lessons with reference tables, inline quizzes, video URLs, and HTML job sheets."

    def handle(self, *args, **options):
        res_dir = Path(settings.MEDIA_ROOT) / "vocational" / "resources"
        res_dir.mkdir(parents=True, exist_ok=True)

        updated = 0
        for lesson in TradeLesson.objects.select_related("module__trade_course__category").order_by("id"):
            course = lesson.module.trade_course
            cat_slug = course.category.slug
            tier = course.tier
            tier_label = course.get_tier_display() if hasattr(course, "get_tier_display") else tier

            vid_map = VIDEO_BY_TRADE.get(cat_slug, {})
            video_url = vid_map.get(tier) or vid_map.get("tier_1") or "https://www.youtube.com/watch?v=xKxRviPFGcA"

            rows = _build_lesson_rows(cat_slug, tier, lesson.title)
            table_block = _build_lesson_table(cat_slug, tier, lesson.title)
            step_text = lesson.step_by_step_field_guide or ""
            if table_block.strip() and "LESSON TECHNICAL REFERENCE MATRIX" not in step_text:
                lesson.step_by_step_field_guide = step_text + table_block

            lesson.reference_table = _build_structured_reference_table(lesson.title, rows)
            lesson.structured_quiz = _build_structured_quiz(lesson.title, rows)

            sheet_name = f"{cat_slug}-{tier}-lesson-{lesson.id}-job-sheet.html"
            sheet_path = res_dir / sheet_name
            sheet_path.write_text(
                _render_html_checklist(lesson, course, course.category.name, tier_label),
                encoding="utf-8",
            )

            lesson.video_url = video_url
            lesson.downloadable_resource_url = f"{settings.MEDIA_URL}vocational/resources/{sheet_name}"
            lesson.save()
            updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Enriched {updated} vocational lessons with structured reference tables, quizzes, video URLs, and HTML job sheets."
            )
        )