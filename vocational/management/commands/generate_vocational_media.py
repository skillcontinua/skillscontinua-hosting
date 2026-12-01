# C:\hosting\skillscontinua_hosting\vocational\management\commands\
# generate_vocational_media.py
from io import BytesIO
from pathlib import Path
import html
import math
import textwrap

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from PIL import Image, ImageDraw, ImageFont

from vocational.models import TradeCategory, TradeCourse, TradeLesson


TRADE_THEMES = {
    "solar-renewable-energy": {
        "short": "SOLAR & PV",
        "accent": (180, 83, 9),
        "hex_accent": "#b45309",
        "secondary": (254, 243, 199),
        "hex_soft": "#fef3c7",
        "dark": (120, 53, 15),
        "icon": "solar",
        "nodes": ["PV ARRAY\n(Voc / Isc)", "DC MCB + SPD\n& FUSE", "MPPT / INVERTER\n(48V / 24V)", "BATTERY BANK\n(LiFePO4 BMS)", "AC SUB-DB\n& LOADS"],
    },
    "smartphone-repair": {
        "short": "PHONE REPAIR",
        "accent": (30, 64, 175),
        "hex_accent": "#1e40af",
        "secondary": (219, 234, 254),
        "hex_soft": "#dbeafe",
        "dark": (30, 58, 138),
        "icon": "phone",
        "nodes": ["ESD MAT & STRAP\n(<1M Ohm)", "HEAT PAD / IPA\nSAFE OPEN", "DIODE / USB METER\nRAIL CHECK", "DISPLAY / FLEX\nDIODE-TESTED", "BATTERY & SEAL\nPOST-TEST"],
    },
    "laptop-pc-hardware-repair": {
        "short": "PC & LAPTOP",
        "accent": (21, 128, 61),
        "hex_accent": "#15803d",
        "secondary": (220, 252, 231),
        "hex_soft": "#dcfce7",
        "dark": (20, 83, 45),
        "icon": "laptop",
        "nodes": ["DC-IN / USB-C PD\n19V-20V CHECK", "MAIN RAIL & VRM\nSHORT CHECK", "RAM / NVMe SSD\nSLOT TEST", "THERMAL PASTE\n& FAN CLEAN", "BIOS / OS / STRESS\nVALIDATION"],
    },
    "cctv-intercom-network-installation": {
        "short": "CCTV & NET",
        "accent": (14, 116, 144),
        "hex_accent": "#0e7490",
        "secondary": (224, 242, 254),
        "hex_soft": "#e0f2fe",
        "dark": (22, 78, 99),
        "icon": "network",
        "nodes": ["IP / HD CAMERAS\n& INTERCOM", "DRIP LOOP & CONDUIT\nT568B CAT6", "POE SWITCH\nPOWER BUDGET", "NVR / ROUTER\nVLAN & RECORDING", "UPS + SURGE\nHANDOVER"],
    },
    "barbing-hairdressing-makeup-nail-art": {
        "short": "BEAUTY & CARE",
        "accent": (157, 23, 77),
        "hex_accent": "#9d174d",
        "secondary": (252, 231, 243),
        "hex_soft": "#fce7f3",
        "dark": (131, 24, 67),
        "icon": "beauty",
        "nodes": ["CLIENT CONSULT\n& PATCH TEST", "EPA / BARBICIDE\nSANITIZATION", "SECTIONING &\nCLIPPER / SHEAR", "SHADE / PREP &\nBONDING / GEL", "AFTERCARE &\nBOOKING LOG"],
    },
}


def _load_font(size: int, bold: bool = False):
    candidates = (
        [
            "C:/Windows/Fonts/arialbd.ttf",
            "C:/Windows/Fonts/segoeuib.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
        if bold
        else [
            "C:/Windows/Fonts/arial.ttf",
            "C:/Windows/Fonts/segoeui.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    )
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                pass
    return ImageFont.load_default()


def _draw_trade_emblem(draw: ImageDraw.Draw, cx: int, cy: int, radius: int, kind: str, fg: tuple[int, int, int], bg: tuple[int, int, int]):
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=fg)
    inner = int(radius * 0.84)
    draw.ellipse([cx - inner, cy - inner, cx + inner, cy + inner], fill=bg, outline=fg, width=2)

    r = int(radius * 0.45)
    if kind == "solar":
        draw.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=fg)
        for angle_deg in range(0, 360, 45):
            rad = math.radians(angle_deg)
            x1 = cx + int((r * 0.65) * math.cos(rad))
            y1 = cy + int((r * 0.65) * math.sin(rad))
            x2 = cx + int((r * 1.05) * math.cos(rad))
            y2 = cy + int((r * 1.05) * math.sin(rad))
            draw.line([x1, y1, x2, y2], fill=fg, width=3)
    elif kind == "phone":
        draw.rounded_rectangle([cx - r // 2, cy - r, cx + r // 2, cy + r], radius=5, outline=fg, width=3)
        draw.line([cx - r // 4, cy - r + 7, cx + r // 4, cy - r + 7], fill=fg, width=2)
    elif kind == "laptop":
        draw.rounded_rectangle([cx - r, cy - int(r * 0.65), cx + r, cy + int(r * 0.25)], radius=4, outline=fg, width=3)
        draw.rectangle([cx - int(r * 1.2), cy + int(r * 0.25), cx + int(r * 1.2), cy + int(r * 0.48)], fill=fg)
    elif kind == "network":
        pts = [(cx, cy - r), (cx - r, cy + r // 2), (cx + r, cy + r // 2)]
        draw.line([pts[0], pts[1]], fill=fg, width=2)
        draw.line([pts[0], pts[2]], fill=fg, width=2)
        draw.line([pts[1], pts[2]], fill=fg, width=2)
        for px, py in pts:
            draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=fg)
    else:
        draw.ellipse([cx - r // 2, cy + r // 3, cx - 2, cy + r], outline=fg, width=3)
        draw.ellipse([cx + 2, cy + r // 3, cx + r // 2, cy + r], outline=fg, width=3)
        draw.line([cx - r // 3, cy - r, cx + r // 4, cy + r // 3], fill=fg, width=3)
        draw.line([cx + r // 3, cy - r, cx - r // 4, cy + r // 3], fill=fg, width=3)


def _render_logo(theme: dict, title: str) -> ContentFile:
    w, h = 512, 512
    img = Image.new("RGB", (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)
    accent = theme["accent"]
    soft = theme["secondary"]

    draw.rectangle([0, 0, w, 86], fill=accent)
    font_badge = _load_font(22, bold=True)
    font_title = _load_font(28, bold=True)
    font_sub = _load_font(17, bold=False)

    draw.text((28, 30), f"SKILL CONTINUA • {theme['short']}", fill=(255, 255, 255), font=font_badge)
    _draw_trade_emblem(draw, w // 2, 205, 84, theme["icon"], accent, soft)

    y = 315
    for line in textwrap.wrap(title, width=26)[:2]:
        bbox = draw.textbbox((0, 0), line, font=font_title)
        lw = bbox[2] - bbox[0]
        draw.text(((w - lw) // 2, y), line, fill=(15, 23, 42), font=font_title)
        y += 36

    sub = "Practical Trade & Certification Track"
    bbox = draw.textbbox((0, 0), sub, font=font_sub)
    draw.text(((w - (bbox[2] - bbox[0])) // 2, y + 10), sub, fill=(71, 85, 105), font=font_sub)

    buf = BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return ContentFile(buf.getvalue())


def _render_banner(theme: dict, course_title: str, badge_label: str, meta_line: str) -> ContentFile:
    w, h = 1200, 420
    img = Image.new("RGB", (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)
    accent = theme["accent"]
    soft = theme["secondary"]

    draw.rectangle([0, 0, w, 72], fill=accent)
    _draw_trade_emblem(draw, 110, 215, 62, theme["icon"], accent, soft)

    font_badge = _load_font(18, bold=True)
    font_title = _load_font(30, bold=True)
    font_meta = _load_font(18, bold=False)
    font_node = _load_font(13, bold=True)

    draw.text((28, 26), badge_label, fill=(255, 255, 255), font=font_badge)

    ty = 112
    for line in textwrap.wrap(course_title, width=48)[:2]:
        draw.text((196, ty), line, fill=(15, 23, 42), font=font_title)
        ty += 38

    draw.text((196, ty + 6), meta_line, fill=(71, 85, 105), font=font_meta)

    nodes = theme["nodes"]
    margin_x = 40
    gap = 18
    box_w = (w - margin_x * 2 - gap * (len(nodes) - 1)) // len(nodes)
    box_y = 265
    box_h = 112

    for i, label in enumerate(nodes):
        bx = margin_x + i * (box_w + gap)
        draw.rounded_rectangle([bx, box_y, bx + box_w, box_y + box_h], radius=8, fill=soft, outline=accent, width=2)
        ny = box_y + 14
        for nline in label.split("\n"):
            bbox = draw.textbbox((0, 0), nline, font=font_node)
            nw = bbox[2] - bbox[0]
            draw.text((bx + (box_w - nw) // 2, ny), nline, fill=(15, 23, 42), font=font_node)
            ny += 22
        if i < len(nodes) - 1:
            ax1 = bx + box_w + 3
            ax2 = bx + box_w + gap - 3
            ay = box_y + box_h // 2
            draw.line([ax1, ay, ax2, ay], fill=accent, width=3)
            draw.polygon([(ax2, ay), (ax2 - 6, ay - 5), (ax2 - 6, ay + 5)], fill=accent)

    buf = BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return ContentFile(buf.getvalue())


def _render_lesson_schematic(theme: dict, lesson: TradeLesson, idx: int) -> ContentFile:
    w, h = 960, 540
    img = Image.new("RGB", (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)
    accent = theme["accent"]
    soft = theme["secondary"]

    draw.rectangle([0, 0, w, 64], fill=accent)
    font_hdr = _load_font(17, bold=True)
    font_title = _load_font(22, bold=True)
    font_sub = _load_font(14, bold=False)
    font_box = _load_font(13, bold=True)
    font_small = _load_font(12, bold=False)

    tier_txt = lesson.module.trade_course.get_tier_display()
    draw.text((24, 22), f"{theme['short']} • {tier_txt} • LESSON {idx:02d}", fill=(255, 255, 255), font=font_hdr)

    t_lines = textwrap.wrap(lesson.title, width=68)[:2]
    ty = 80
    for line in t_lines:
        draw.text((28, ty), line, fill=(15, 23, 42), font=font_title)
        ty += 28

    draw.text((28, ty + 2), f"Module: {lesson.module.title}  |  Est. Time: {lesson.estimated_minutes} mins", fill=(71, 85, 105), font=font_sub)

    stages = [
        ("STAGE 1: PREP & ISOLATE", "Safety / PPE / Meter Check"),
        ("STAGE 2: CORE EXECUTION", textwrap.shorten(lesson.title.split(":", 1)[-1].strip(), width=28, placeholder="...")),
        ("STAGE 3: VERIFY & LOG", "Measure / Test / Trap Check"),
    ]
    top_y = ty + 38
    stage_w = 276
    stage_h = 112
    gap = 31
    start_x = 28

    for s_idx, (st_head, st_desc) in enumerate(stages):
        sx = start_x + s_idx * (stage_w + gap)
        draw.rounded_rectangle([sx, top_y, sx + stage_w, top_y + stage_h], radius=8, fill=soft, outline=accent, width=2)
        draw.rectangle([sx, top_y, sx + stage_w, top_y + 28], fill=accent)
        draw.text((sx + 10, top_y + 6), st_head, fill=(255, 255, 255), font=font_box)
        for d_i, d_line in enumerate(textwrap.wrap(st_desc, width=34)[:2]):
            draw.text((sx + 12, top_y + 42 + d_i * 22), d_line, fill=(15, 23, 42), font=font_small)
        if s_idx < len(stages) - 1:
            ax1 = sx + stage_w + 4
            ax2 = sx + stage_w + gap - 4
            ay = top_y + stage_h // 2
            draw.line([ax1, ay, ax2, ay], fill=accent, width=3)
            draw.polygon([(ax2, ay), (ax2 - 7, ay - 5), (ax2 - 7, ay + 5)], fill=accent)

    bot_y = top_y + stage_h + 26
    bot_h = max(130, h - bot_y - 24)
    panel_w = (w - 28 * 2 - 20) // 2

    draw.rounded_rectangle([28, bot_y, 28 + panel_w, bot_y + bot_h], radius=8, fill=(255, 255, 255), outline=(148, 163, 184), width=1)
    draw.text((40, bot_y + 10), "SCHEMATIC & INSPECTION FOCUS", fill=accent, font=font_box)
    vis_source = lesson.diagram_or_visual_guide or lesson.learning_objectives
    vis_clean = " ".join(line.strip(" |-•") for line in vis_source.splitlines() if line.strip() and not line.strip().startswith("---"))
    vy = bot_y + 34
    for vline in textwrap.wrap(vis_clean, width=52)[:4]:
        draw.text((40, vy), vline, fill=(30, 41, 59), font=font_small)
        vy += 20

    rx = 28 + panel_w + 20
    draw.rounded_rectangle([rx, bot_y, rx + panel_w, bot_y + bot_h], radius=8, fill=(255, 251, 235), outline=(217, 119, 6), width=1)
    draw.text((rx + 12, bot_y + 10), "TRAP AVOIDANCE & SIGN-OFF", fill=(180, 83, 9), font=font_box)
    trap_source = lesson.safety_and_traps or lesson.checkpoint_questions or lesson.practice_activity
    trap_clean = " ".join(line.strip(" |-•") for line in trap_source.splitlines() if line.strip())
    ry = bot_y + 34
    for rline in textwrap.wrap(trap_clean, width=52)[:4]:
        draw.text((rx + 12, ry), rline, fill=(69, 26, 3), font=font_small)
        ry += 20

    buf = BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return ContentFile(buf.getvalue())


def _render_lesson_svg(theme: dict, lesson: TradeLesson, idx: int) -> str:
    accent = theme.get("hex_accent", "#1e293b")
    soft = theme.get("hex_soft", "#e2e8f0")
    header_txt = html.escape(f"{theme['short']} • {lesson.module.trade_course.get_tier_display()} • LESSON {idx:02d}")
    title_txt = html.escape(textwrap.shorten(lesson.title, width=78, placeholder="..."))
    sub_txt = html.escape(f"Module: {lesson.module.title} | Est. Time: {lesson.estimated_minutes} mins")
    nodes = theme.get("nodes", ["PREPARE", "ISOLATE", "EXECUTE", "VERIFY", "HANDOVER"])

    boxes_svg = []
    start_x = 32
    gap = 18
    box_w = 166
    for i, raw_label in enumerate(nodes[:5]):
        bx = start_x + i * (box_w + gap)
        lines = [html.escape(part) for part in raw_label.split("\n")[:2]]
        t_spans = "".join(
            f'<tspan x="{bx + box_w // 2}" dy="{18 if li > 0 else 0}">{ln}</tspan>'
            for li, ln in enumerate(lines)
        )
        boxes_svg.append(
            f'<rect x="{bx}" y="165" width="{box_w}" height="74" rx="8" fill="{soft}" stroke="{accent}" stroke-width="2"/>'
            f'<text x="{bx + box_w // 2}" y="196" text-anchor="middle" font-family="Arial, sans-serif" '
            f'font-size="12" font-weight="bold" fill="#0f172a">{t_spans}</text>'
        )
        if i < len(nodes[:5]) - 1:
            ax1 = bx + box_w + 3
            ax2 = bx + box_w + gap - 3
            boxes_svg.append(
                f'<line x1="{ax1}" y1="202" x2="{ax2}" y2="202" stroke="{accent}" stroke-width="2.5"/>'
            )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 280" width="960" height="280" role="img" aria-label="{title_txt}">
  <rect x="0" y="0" width="960" height="280" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
  <rect x="0" y="0" width="960" height="46" rx="10" fill="{accent}"/>
  <text x="20" y="29" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#ffffff">{header_txt}</text>
  <text x="24" y="82" font-family="Arial, sans-serif" font-size="20" font-weight="bold" fill="#0f172a">{title_txt}</text>
  <text x="24" y="108" font-family="Arial, sans-serif" font-size="13" fill="#475569">{sub_txt}</text>
  {"".join(boxes_svg)}
</svg>
"""


class Command(BaseCommand):
    help = "Generates trade emblems, tier banners, lesson schematic PNGs, and static SVG diagrams."

    def handle(self, *args, **options):
        media_root = Path(settings.MEDIA_ROOT)
        media_root.mkdir(parents=True, exist_ok=True)

        static_svg_dir = Path(settings.BASE_DIR) / "vocational" / "static" / "vocational" / "diagrams"
        static_svg_dir.mkdir(parents=True, exist_ok=True)

        cat_count = 0
        course_count = 0
        lesson_count = 0

        for cat in TradeCategory.objects.all().order_by("id"):
            theme = TRADE_THEMES.get(
                cat.slug,
                {
                    "short": cat.name[:14].upper(),
                    "accent": (30, 41, 59),
                    "hex_accent": "#1e293b",
                    "secondary": (226, 232, 240),
                    "hex_soft": "#e2e8f0",
                    "dark": (15, 23, 42),
                    "icon": "solar",
                    "nodes": ["ASSESS", "PREPARE", "EXECUTE", "VERIFY", "HANDOVER"],
                },
            )

            logo_file = _render_logo(theme, cat.name)
            cat.logo_image.save(f"vocational/categories/{cat.slug}-logo.png", logo_file, save=True)
            cat_count += 1

            courses = TradeCourse.objects.filter(category=cat).order_by("tier", "id")
            for course in courses:
                tier_label = course.get_tier_display() if hasattr(course, "get_tier_display") else course.tier.upper()
                banner_file = _render_banner(
                    theme=theme,
                    course_title=course.title,
                    badge_label=f"{theme['short']} | {tier_label}",
                    meta_line=f"Level: {course.level}  •  Duration: {course.duration_hours}h  •  {course.credential_awarded}",
                )
                course.banner_image.save(
                    f"vocational/courses/{course.slug}-banner.png",
                    banner_file,
                    save=True,
                )
                course_count += 1

                lessons = TradeLesson.objects.filter(module__trade_course=course).order_by(
                    "module__order", "order", "id"
                )
                for idx, lesson in enumerate(lessons, start=1):
                    lesson_file = _render_lesson_schematic(theme, lesson, idx)
                    lesson.visual_image.save(
                        f"vocational/lessons/{course.slug}-lesson-{idx:02d}.png",
                        lesson_file,
                        save=False,
                    )

                    base_slug = slugify(lesson.title)[:60] or f"lesson-{lesson.id}"
                    svg_filename = f"{course.slug}-{idx:02d}-{base_slug}.svg"
                    (static_svg_dir / svg_filename).write_text(
                        _render_lesson_svg(theme, lesson, idx),
                        encoding="utf-8",
                    )
                    lesson.visual_asset_path = f"vocational/diagrams/{svg_filename}"
                    if not lesson.visual_caption:
                        lesson.visual_caption = f"{lesson.title} — Field Workflow & Inspection Schematic"
                    lesson.save()
                    lesson_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Generated media in {media_root} and SVGs in {static_svg_dir}: "
                f"{cat_count} trade logos, {course_count} tier banners, {lesson_count} lesson diagrams."
            )
        )