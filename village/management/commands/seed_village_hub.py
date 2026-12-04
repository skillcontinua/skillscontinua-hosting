from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from village.models import (
    CommunityPost,
    ForumReply,
    ForumTopic,
    MediaStream,
    MonetizationOffer,
    SocialChannel,
)


class Command(BaseCommand):
    help = "Idempotently populates The Village hub with field guides, success stories, media streams, mentor Q&A, channels, and 3-tier offers."

    def handle(self, *args, **options):
        User = get_user_model()
        mentor_user = (
            User.objects.filter(is_superuser=True).order_by("id").first()
            or User.objects.order_by("id").first()
        )
        if not mentor_user:
            mentor_user = User.objects.create_user(
                username="village_mentor",
                email="mentor@skillscontinua.org",
                password="ChangeMeNow123!",
                is_staff=True,
            )

        posts_data = [
            {
                "slug": "sizing-hybrid-solar-pv-strings-without-blowing-mppt",
                "title": "Field Bulletin: Sizing Hybrid Solar PV Strings Without Exceeding MPPT Voc Limits",
                "category": "field_tip",
                "related_trade_pillar": "Solar & Renewable Energy",
                "tier_visibility": "tier_1",
                "is_featured": True,
                "summary": "Why cold-morning open-circuit voltage (Voc) spikes destroy 150V/450V MPPT controllers—and the exact 1.15x temperature margin formula every installer must verify.",
                "content": (
                    "Many solar callbacks happen on cool, bright mornings when panel Open-Circuit Voltage (Voc) rises 10–14% above the STC nameplate rating.\n\n"
                    "1. Always multiply string Voc at 25°C by 1.15 before comparing against the MPPT controller maximum PV input voltage.\n"
                    "2. Never connect the PV array breaker before the battery bank breaker is closed and bus voltage is stabilized.\n"
                    "3. Install Type-2 DC Surge Protective Devices (SPDs) bonded to a verified earth rod below 5 Ohms."
                ),
            },
            {
                "slug": "half-split-power-rail-diagnostics-laptops-smartphones",
                "title": "Technician Guide: Half-Split Power-Rail Diagnostics for No-Power Laptops & Phones",
                "category": "blog",
                "related_trade_pillar": "Hardware & Device Repair",
                "tier_visibility": "tier_1",
                "is_featured": True,
                "summary": "Stop replacing charging ICs blindly. Use a USB-C PD meter, diode-mode resistance checks, and thermal inspection to isolate shorted rails in under 10 minutes.",
                "content": (
                    "Blindly swapping components wastes inventory and lifts delicate motherboard pads.\n\n"
                    "Step 1: Disconnect the internal lithium-ion battery flex cable first.\n"
                    "Step 2: Measure input negotiation on a USB-C Power-Z meter (check whether the board stalls at 5V 0.02A or negotiates 20V).\n"
                    "Step 3: Check main B+ and 3.3V/5V always-on inductors in diode mode against ground before applying controlled current injection."
                ),
            },
            {
                "slug": "from-roadside-bench-to-verified-qr-solar-contractor",
                "title": "Graduate Story: Scaling From Single-Room Inverter Repairs to Commercial Micro-Grids",
                "category": "success_story",
                "related_trade_pillar": "Solar & Renewable Energy",
                "tier_visibility": "tier_1",
                "is_featured": True,
                "summary": "How documenting load audits, commissioning checklists, and QR-verifiable SkillsContinua credentials won commercial clinic and school maintenance contracts.",
                "content": (
                    "Clients pay premium rates when they see structured safety documentation instead of guesswork.\n\n"
                    "By presenting a printed load-audit table, torque-checked battery busbars, and a scannable SkillsContinua Tier 3 QR transcript, "
                    "technicians convert one-off emergency callouts into annual preventive maintenance retainers."
                ),
            },
            {
                "slug": "cat6-pure-copper-vs-cca-poe-cctv-night-dropouts",
                "title": "CCTV & Networking Trap: Why CCA Ethernet Cable Causes Night-Time Camera Dropouts",
                "category": "field_tip",
                "related_trade_pillar": "CCTV & Networking",
                "tier_visibility": "tier_1",
                "is_featured": False,
                "summary": "Cameras work at noon and go offline at 7 PM when infrared LEDs switch on. Here is the DC loop-resistance physics behind Copper-Clad Aluminium (CCA) failures.",
                "content": (
                    "Copper-Clad Aluminium (CCA) has roughly 55% higher DC resistance than solid bare-copper Cat6.\n\n"
                    "When night falls and IR illuminators draw peak PoE wattage over a 75-meter run, voltage drops below the camera regulator threshold and triggers endless reboot loops. "
                    "Always verify solid bare copper AWG23/24 markings and terminate both ends to T568B."
                ),
            },
            {
                "slug": "commercial-broiler-catfish-weekly-fcr-ledger",
                "title": "Agribusiness Playbook: Tracking Weekly Feed Conversion Ratio (FCR) to Protect Margins",
                "category": "industry_news",
                "related_trade_pillar": "Agribusiness & Livestock",
                "tier_visibility": "tier_1",
                "is_featured": False,
                "summary": "Feed accounts for 65–75% of livestock production cost. Learn the 7-day sample weighing protocol that catches water-quality or ration drift early.",
                "content": (
                    "Profitable farms measure Feed Conversion Ratio (Total Feed Fed ÷ Total Weight Gained) every 7 days rather than waiting until harvest.\n\n"
                    "Combine all-in/all-out pen sanitation, clean chlorine-free drinking water, and pre-agreed buyer offtake schedules before stocking day-old chicks or fingerlings."
                ),
            },
            {
                "slug": "executive-articulation-structured-client-scoping",
                "title": "Articulation & Leadership: Framing Technical Quotes So Clients Approve Without Haggling",
                "category": "blog",
                "related_trade_pillar": "Articulation & Communication",
                "tier_visibility": "tier_1",
                "is_featured": False,
                "summary": "Replace vague lump-sum prices with a 3-part Problem, Tolerance Standard, and Warranty Deliverable brief that builds instant executive trust.",
                "content": (
                    "Whether pitching a web platform or an industrial electrical overhaul, decision-makers approve clarity.\n\n"
                    "Structure every proposal in three concise blocks: (1) Diagnostic Baseline, (2) Quantified Deliverable & Safety Standard, and (3) Post-Handover Verification Guarantee."
                ),
            },
        ]

        created_posts = 0
        for item in posts_data:
            _, created = CommunityPost.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "title": item["title"],
                    "author": mentor_user,
                    "category": item["category"],
                    "related_trade_pillar": item["related_trade_pillar"],
                    "tier_visibility": item["tier_visibility"],
                    "summary": item["summary"],
                    "content": item["content"],
                    "is_published": True,
                    "is_featured": item["is_featured"],
                },
            )
            if created:
                created_posts += 1

        media_data = [
            {
                "title": "60-Second Bench Check: Spotting a Shorted Main Power Rail Before Applying Power",
                "media_type": "reel",
                "related_trade_pillar": "Hardware & Device Repair",
                "duration_label": "60 sec",
                "description": "Fast multimeter diode-mode walkthrough for intake triage on dead laptops and smartphones.",
                "external_url": "https://www.youtube.com/results?search_query=laptop+motherboard+short+circuit+diode+mode+multimeter",
            },
            {
                "title": "Low-Data Field Podcast: 7 Costly Mistakes on Hybrid Solar & LiFePO4 Installations",
                "media_type": "podcast",
                "related_trade_pillar": "Solar & Renewable Energy",
                "duration_label": "14 mins",
                "description": "Audio-first breakdown of BMS communication cables, DC breaker sizing, and surge earthing.",
                "external_url": "https://www.youtube.com/results?search_query=hybrid+solar+inverter+lifepo4+installation+best+practices",
            },
            {
                "title": "Workshop Replay: Designing Multi-Language Django & Cloud Platforms on Lean RAM",
                "media_type": "webinar",
                "related_trade_pillar": "Software, Web & AI",
                "duration_label": "28 mins",
                "description": "Architecture walkthrough covering query prefetch optimization, offline translation sync, and zero-downtime deploys.",
                "external_url": "https://www.youtube.com/results?search_query=django+performance+optimization+select_related+production",
            },
            {
                "title": "60-Second Field Tip: Crimping & Weather-Sealing Outdoor IP67 PoE Connectors",
                "media_type": "reel",
                "related_trade_pillar": "CCTV & Networking",
                "duration_label": "55 sec",
                "description": "How proper drip loops and waterproof glands prevent moisture corrosion inside RJ45 couplers.",
                "external_url": "https://www.youtube.com/results?search_query=outdoor+poe+camera+waterproof+connector+drip+loop",
            },
        ]

        created_media = 0
        for m in media_data:
            _, created = MediaStream.objects.update_or_create(
                title=m["title"],
                defaults={
                    "media_type": m["media_type"],
                    "related_trade_pillar": m["related_trade_pillar"],
                    "tier_visibility": "tier_1",
                    "description": m["description"],
                    "external_url": m["external_url"],
                    "duration_label": m["duration_label"],
                    "is_featured": True,
                },
            )
            if created:
                created_media += 1

        topics_data = [
            {
                "slug": "welcome-village-mentor-qa-guidelines",
                "title": "Welcome to The Village Mentor Q&A — How to Post Field Readings for Fast Answers",
                "pillar_tag": "Study & Certification Help",
                "is_pinned": True,
                "body": (
                    "Welcome to SkillsContinua's peer & mentor hub! When asking a diagnostic question, include:\n"
                    "1. Equipment/system model and rated voltage/spec\n"
                    "2. Exact multimeter, software log, or field measurements already taken\n"
                    "3. Safety checks completed so far."
                ),
                "reply": (
                    "Verified Mentor Tip: Including your baseline voltage or error log in the first post helps mentors pinpoint the exact subsystem in a single reply."
                ),
            },
            {
                "slug": "lifepo4-bms-cutoff-vs-inverter-low-voltage-setting",
                "title": "Setting Inverter Low-Voltage Cutoff Above LiFePO4 BMS Protection Threshold",
                "pillar_tag": "Solar & Renewable Energy",
                "is_pinned": False,
                "body": (
                    "If a 48V LiFePO4 battery BMS trips on low voltage during overnight loads, the inverter shuts down completely and cannot auto-restart when morning solar arrives. "
                    "What cutoff voltage buffer do experienced installers set on 48V (16S) packs?"
                ),
                "reply": (
                    "Set the inverter low-DC cutoff around 46.5V–47.0V (approx. 2.90V–2.94V per cell) so the inverter cleanly pauses AC output while keeping the BMS awake to accept MPPT solar charging at sunrise."
                ),
            },
            {
                "slug": "nvme-ssd-not-detected-in-uefi-after-thermal-service",
                "title": "M.2 NVMe SSD Not Showing in UEFI BIOS After Heatsink Repaste",
                "pillar_tag": "Hardware & Device Repair",
                "is_pinned": False,
                "body": (
                    "After cleaning dust and renewing thermal paste on a customer laptop, the system boots straight to BIOS and shows no bootable NVMe drive. What should be checked first?"
                ),
                "reply": (
                    "Disconnect the battery flex first, reseat the M.2 drive firmly at a 30-degree insertion angle before tightening the standoff screw, and verify UEFI storage mode (AHCI vs RAID/VMD) was not reset when CMOS drained."
                ),
            },
        ]

        created_topics = 0
        for t in topics_data:
            topic, created = ForumTopic.objects.update_or_create(
                slug=t["slug"],
                defaults={
                    "title": t["title"],
                    "pillar_tag": t["pillar_tag"],
                    "started_by": mentor_user,
                    "body": t["body"],
                    "is_pinned": t["is_pinned"],
                },
            )
            if created:
                created_topics += 1
            if not topic.replies.exists():
                ForumReply.objects.create(
                    topic=topic,
                    author=mentor_user,
                    message=t["reply"],
                    is_verified_mentor_answer=True,
                )

        channels_data = [
            ("whatsapp", "Join WhatsApp Trade & Mentor Hub", "https://whatsapp.com/channel/0029VaSkillsContinua", "15K+ Learners"),
            ("youtube", "SkillsContinua Field Lab on YouTube", "https://www.youtube.com/@SkillsContinua", "Video Walkthroughs"),
            ("telegram", "Telegram Technician Q&A Channel", "https://t.me/skillscontinua", "Daily Field Tips"),
            ("linkedin", "SkillsContinua Verified Alumni Network", "https://www.linkedin.com/company/skillscontinua", "Employer Hub"),
        ]
        for platform, label, url, count_lbl in channels_data:
            SocialChannel.objects.update_or_create(
                platform=platform,
                defaults={
                    "handle_or_label": label,
                    "url": url,
                    "follower_count_label": count_lbl,
                    "is_active": True,
                },
            )

        offers_data = [
            {
                "tier": "tier_1",
                "offer_type": "tier_1_free",
                "title": "Tier 1 — Foundation & Bench Readiness",
                "price_display": "Free Access",
                "credential_summary": "Tier 1 Readiness Record & Printable Job Sheets",
                "description": "Access foundational manuals, safety protocols, technical SVG schematics, and audio briefings across all trade and academic pillars.",
                "call_to_action_text": "Explore Free Courses",
                "action_url": "/vocational/",
                "order": 1,
                "is_highlighted": False,
            },
            {
                "tier": "tier_2",
                "offer_type": "tier_2_proficiency",
                "title": "Tier 2 — Practical Proficiency Track",
                "price_display": "Affordable Tier Access",
                "credential_summary": "Verified Tier 2 Proficiency Certificate",
                "description": "Master hands-on diagnostics, fault isolation, structured reference standards, and real-world client workflow drills.",
                "call_to_action_text": "Browse Vocational Tracks",
                "action_url": "/vocational/",
                "order": 2,
                "is_highlighted": True,
            },
            {
                "tier": "tier_3",
                "offer_type": "tier_3_professional",
                "title": "Tier 3 — Master Practitioner & QR Credential",
                "price_display": "Full Mastery + QR ID",
                "credential_summary": "Publicly Verifiable QR Certificate & Competency Transcript",
                "description": "Earn tamper-evident QR credentials and competency transcripts verifiable online by employers, NGOs, and commercial clients.",
                "call_to_action_text": "Verify a Credential",
                "action_url": "/assessments/verify/",
                "order": 3,
                "is_highlighted": False,
            },
        ]
        for off in offers_data:
            MonetizationOffer.objects.update_or_create(
                title=off["title"],
                defaults={
                    "tier": off["tier"],
                    "offer_type": off["offer_type"],
                    "price_display": off["price_display"],
                    "credential_summary": off["credential_summary"],
                    "description": off["description"],
                    "call_to_action_text": off["call_to_action_text"],
                    "action_url": off["action_url"],
                    "order": off["order"],
                    "is_highlighted": off["is_highlighted"],
                    "is_active": True,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Village hub seeded: +{created_posts} posts, +{created_media} media streams, +{created_topics} forum topics (total posts={CommunityPost.objects.count()}, topics={ForumTopic.objects.count()}, replies={ForumReply.objects.count()})."
            )
        )
