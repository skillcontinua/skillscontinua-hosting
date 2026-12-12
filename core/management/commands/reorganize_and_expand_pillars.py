from django.core.management.base import BaseCommand
from django.db import transaction
from vocational.models import TradeCategory, TradeCourse
from pedagogy.models import PedagogicCourse, PedagogicModule, PedagogicLesson
from andragogy.models import AndragogicCourse, AndragogicModule, AndragogicLesson
from heutagogy.models import HeutagogicCourse, HeutagogicModule, HeutagogicLesson
from cybergogy.models import CybergogicCourse, CybergogicModule, CybergogicLesson
from articulation.models import ArticulationCourse, ArticulationModule, ArticulationLesson


EXPANSION_CATALOG = [
    # CYBERGOGY (2 new deep courses -> 6 total)
    {
        "model": CybergogicCourse, "mod_model": CybergogicModule, "les_model": CybergogicLesson,
        "slug": "cybergogy-card-5-ai-automation",
        "title": "Card 5: Applied AI Prompt Engineering, Workflow Automation & Local LLMs",
        "pillar": "Cybergogy", "tier": "tier_2", "is_free_tier": False, "level": "Intermediate", "duration_hours": 36,
        "credential_awarded": "Tier 2 Cybergogy AI & Automation Proficiency Certificate",
        "description": "Design deterministic prompt pipelines, structured JSON outputs, document QA workflows, and low-bandwidth Python automation scripts with human-in-the-loop verification.",
        "required_tools": "Python 3.11+, VS Code, REST API Client, Local/Cloud LLM Sandbox, Git CLI",
        "safety_guidelines": "Never paste API keys, passwords, or private client PII into public AI prompts; always validate generated code and financial figures.",
        "field_tips_summary": "Force structured schemas and self-verification checks so AI drafts never hallucinate technical specs or pricing.",
        "extra": {"software_stack": "Python 3.11, JSON Schema, REST APIs, CLI Tools, Git", "certification_alignment": "Applied AI Systems & Workflow Automation"},
        "modules": [
            ("Deterministic Prompt Architecture & Schema Control", "tier_1", [
                ("Role, Constraint & Output Schema Framing", 25, True),
                ("Few-Shot Grounding & Hallucination Guardrails", 30, False),
                ("Iterative Critique & Self-Verification Loops", 30, False),
            ]),
            ("Python & API Task Automation", "tier_2", [
                ("Batch CSV/Document Cleaning & Translation Pipelines", 35, False),
                ("Webhook & Scheduled Report Automation", 35, False),
                ("Rate-Limit Handling, Caching & Offline Fallbacks", 30, False),
            ]),
            ("Applied AI Deployment for Small Enterprises", "tier_2", [
                ("Customer Support & Knowledge-Base Triage", 30, False),
                ("Automated Technical Quoting & Scope Drafting", 35, False),
                ("Audit Logging & Data Privacy Compliance", 30, False),
            ]),
        ],
    },
    {
        "model": CybergogicCourse, "mod_model": CybergogicModule, "les_model": CybergogicLesson,
        "slug": "cybergogy-card-6-cloud-devops",
        "title": "Card 6: Linux Server Administration, DNS Routing & Cloud Deployment",
        "pillar": "Cybergogy", "tier": "tier_3", "is_free_tier": False, "level": "Advanced", "duration_hours": 48,
        "credential_awarded": "Tier 3 Cybergogy Cloud & Infrastructure Master QR Credential",
        "description": "Configure DNS A/CNAME records, TLS certificates, Linux systemd/Gunicorn services, PostgreSQL backups, and zero-downtime cloud deployments.",
        "required_tools": "Linux Shell (Ubuntu/Debian), SSH, Dig/Nslookup, Gunicorn, PostgreSQL, Git",
        "safety_guidelines": "Enforce SSH key authentication, UFW firewall rules, automated off-site DB dumps, and least-privilege environment secrets.",
        "field_tips_summary": "Always verify DNS propagation with nslookup/dig and test SSL + ALLOWED_HOSTS immediately after binding any custom domain.",
        "extra": {"software_stack": "Linux, Nginx/Gunicorn, PostgreSQL, DNS/TLS, Render/Cloud", "certification_alignment": "Linux & Cloud Infrastructure Operations"},
        "modules": [
            ("DNS, Subdomains & TLS Certificate Lifecycle", "tier_1", [
                ("A, AAAA, CNAME & MX Record Resolution Physics", 25, True),
                ("Diagnosing NXDOMAIN, Propagation & ISP Blocks", 30, False),
                ("Automated HTTPS/TLS Provisioning & HSTS", 30, False),
            ]),
            ("Production Web & Database Operations", "tier_2", [
                ("WSGI/ASGI Worker Tuning on Lean Memory", 35, False),
                ("PostgreSQL Connection Pooling & Scheduled Backups", 35, False),
                ("Static Asset Compression & CDN Caching", 30, False),
            ]),
            ("Incident Response & Zero-Downtime Rollbacks", "tier_3", [
                ("Log Forensics & HTTP 400/500 Root-Cause Triage", 35, False),
                ("Environment Secrets & Credential Rotation", 30, False),
                ("Automated CI/CD Deploy Hooks & Health Checks", 35, False),
            ]),
        ],
    },
    # PEDAGOGY (2 new deep courses -> 6 total)
    {
        "model": PedagogicCourse, "mod_model": PedagogicModule, "les_model": PedagogicLesson,
        "slug": "pedagogy-card-5-stem-labs",
        "title": "Card 5: Hands-On STEM & Technical Workshop Lab Facilitation",
        "pillar": "Pedagogy", "tier": "tier_2", "is_free_tier": False, "level": "Intermediate", "duration_hours": 32,
        "credential_awarded": "Tier 2 Pedagogic STEM & Workshop Lab Facilitator Certificate",
        "description": "Structure safe, high-retention practical bench sessions for youth and school learners using 4-stage live demonstrations and low-cost lab kits.",
        "required_tools": "Lesson Observation Rubric, Bench Safety Checklist, Low-Voltage Lab Kit, Whiteboard/SVG Diagrams",
        "safety_guidelines": "Conduct tool-handling briefings and PPE checks before energizing any bench circuit or mechanical trainer.",
        "field_tips_summary": "Never touch a student's tool during a demo—guide their hand position verbally so muscle memory forms under supervision.",
        "extra": {"grade_level": "Upper Primary, Secondary & Technical College", "guardian_guidance_notes": "Includes home-practice safety checklists so guardians can verify tool storage and low-voltage boundaries."},
        "modules": [
            ("The 4-Stage Practical Demonstration Protocol", "tier_1", [
                ("Silent Full-Speed Demonstration for Mental Modeling", 25, True),
                ("Slow-Motion Breakdown with Causal Explanations", 30, False),
                ("Learner-Narrated Walkthrough & Guided First Attempt", 30, False),
            ]),
            ("Low-Cost STEM & Vocational Lab Design", "tier_2", [
                ("Building Circuit & Measurement Boards from Local Parts", 35, False),
                ("Visual Schematic Reading for Young Learners", 30, False),
                ("Managing Rotating Bench Stations in Large Classes", 30, False),
            ]),
            ("Guardian Engagement & Safe Home Practice", "tier_2", [
                ("Designing Zero-Hazard Home Observation Tasks", 25, False),
                ("Guardian Progress Briefs & Portfolio Checklists", 30, False),
                ("Inclusive Support for Neurodiverse & Multilingual Students", 30, False),
            ]),
        ],
    },
    {
        "model": PedagogicCourse, "mod_model": PedagogicModule, "les_model": PedagogicLesson,
        "slug": "pedagogy-card-6-hybrid-delivery",
        "title": "Card 6: Low-Bandwidth Digital Classroom & Hybrid Curriculum Delivery",
        "pillar": "Pedagogy", "tier": "tier_3", "is_free_tier": False, "level": "Advanced", "duration_hours": 36,
        "credential_awarded": "Tier 3 Pedagogic Hybrid Curriculum Architect QR Credential",
        "description": "Deliver interactive lessons, printable study notes, audio briefings, and offline-resilient assessments in connectivity-constrained schools.",
        "required_tools": "Offline Lesson Packet Builder, Audio Recorder, Printable Worksheet Templates, LMS Analytics",
        "safety_guidelines": "Protect student identity data and enforce age-appropriate safe browsing across shared school devices.",
        "field_tips_summary": "Pair every 10-minute audio or text module with a printable 1-page diagram so learning continues even when mobile data drops.",
        "extra": {"grade_level": "Primary, Secondary & Community Learning Centers", "guardian_guidance_notes": "Provides offline printable study sheets and audio review prompts for family-supported study."},
        "modules": [
            ("Designing Low-Data & Offline-First Lesson Packets", "tier_1", [
                ("Structuring Text-First Micro-Lessons Under 50 KB", 25, True),
                ("Using Crisp SVG Schematics Instead of Heavy Video", 30, False),
                ("Audio-First Summaries for Commuting & Home Review", 30, False),
            ]),
            ("Formative Checkpoints & Diagnostic Feedback", "tier_2", [
                ("Writing Distractor-Rich Multiple-Choice Diagnostics", 30, False),
                ("Rapid Error-Pattern Grouping Across 50+ Learners", 30, False),
                ("Peer-Buddy Pairing & Remediation Loops", 30, False),
            ]),
            ("Institutional Curriculum Governance & Reporting", "tier_3", [
                ("Mapping Lessons to National & International Standards", 35, False),
                ("Tracking Cohort Completion & Competency Transcripts", 30, False),
                ("Training Co-Teachers & Community Mentors", 35, False),
            ]),
        ],
    },
    # ANDRAGOGY (2 new deep courses -> 6 total)
    {
        "model": AndragogicCourse, "mod_model": AndragogicModule, "les_model": AndragogicLesson,
        "slug": "andragogy-card-5-coop-finance",
        "title": "Card 5: Cooperative Formation, Bookkeeping & Institutional Grant Readiness",
        "pillar": "Andragogy", "tier": "tier_2", "is_free_tier": False, "level": "Intermediate", "duration_hours": 36,
        "credential_awarded": "Tier 2 Andragogy Cooperative & Enterprise Finance Certificate",
        "description": "Register compliant cooperatives or social enterprises, separate personal vs. workshop cash flow, maintain double-entry records, and prepare donor/NGO pro-forma budgets.",
        "required_tools": "Cashbook Ledger / Spreadsheet, Pro-Forma Invoice Template, CAC/Cooperative Checklist, Receipt Book",
        "safety_guidelines": "Never commingle client deposits or grant funds with personal household spending; require dual sign-off on cooperative disbursements.",
        "field_tips_summary": "Institutional donors and NGOs fund verifiable pro-forma budgets with clear unit costs and community impact metrics—never lump-sum estimates.",
        "extra": {"estimated_startup_capital": "NGN 50,000 - 250,000 (Micro-Cooperative / Workshop Setup)", "target_income_potential": "NGN 150,000 - 450,000/month via structured service contracts & grants"},
        "modules": [
            ("Legal Structure & Compliance for Artisans & NGOs", "tier_1", [
                ("Choosing Business Name, LLC, Cooperative, or Incorporated Trustees", 25, True),
                ("Opening Corporate Bank Accounts & Payment Gateways", 30, False),
                ("Tax Identification & Statutory Filing Basics", 30, False),
            ]),
            ("Workshop Cash-Flow & Inventory Control", "tier_2", [
                ("Daily Cashbook, Parts Markup & Labor Rate Separation", 35, False),
                ("Preventing Spare-Parts Shrinkage & Warranty Losses", 30, False),
                ("Monthly Profit-and-Loss Reconciliation", 30, False),
            ]),
            ("Grant Proposals, Pro-Forma Invoices & Donor Reporting", "tier_2", [
                ("Structuring Vendor-Direct In-Kind Pro-Forma Budgets", 35, False),
                ("Measuring Beneficiary Outcomes & Competency KPIs", 30, False),
                ("Transparent Financial & Impact Reporting", 30, False),
            ]),
        ],
    },
    {
        "model": AndragogicCourse, "mod_model": AndragogicModule, "les_model": AndragogicLesson,
        "slug": "andragogy-card-6-client-trust",
        "title": "Card 6: Intake Diagnostics, Written Warranties & Repeat Commercial Contracts",
        "pillar": "Andragogy", "tier": "tier_3", "is_free_tier": False, "level": "Advanced", "duration_hours": 40,
        "credential_awarded": "Tier 3 Andragogy Commercial Service Operations QR Credential",
        "description": "Eliminate customer disputes through documented intake inspections, transparent 3-tier quotes, written warranty boundaries, and recurring B2B maintenance retainers.",
        "required_tools": "Digital/Paper Intake Job Card, 3-Option Quote Sheet, SLA Maintenance Contract Template",
        "safety_guidelines": "Document pre-existing faults and obtain signed client authorization before opening any customer device, vehicle, or electrical panel.",
        "field_tips_summary": "A signed 60-second intake checklist prevents 90% of post-repair disputes over pre-existing scratches, dead batteries, or missing accessories.",
        "extra": {"estimated_startup_capital": "NGN 20,000 - 80,000 (Documentation, Branding & Diagnostic Intake Kit)", "target_income_potential": "NGN 250,000 - 700,000/month via B2B retainers & repeat clients"},
        "modules": [
            ("Zero-Dispute Customer Intake & Triage", "tier_1", [
                ("Pre-Service Condition Photos & Signed Job Cards", 25, True),
                ("Separating Diagnostic Fees from Repair Execution", 30, False),
                ("Setting Realistic Turnaround & Parts-Sourcing Timelines", 25, False),
            ]),
            ("Transparent Quoting & Warranty Engineering", "tier_2", [
                ("Presenting Good / Better / Best Repair Options", 30, False),
                ("Defining Clear 30-to-90-Day Workmanship Warranties", 30, False),
                ("Handling Callback Repairs Gracefully Without Margin Loss", 30, False),
            ]),
            ("B2B Maintenance Retainers & Institutional Accounts", "tier_3", [
                ("Pitching Preventive Maintenance to Schools, Clinics & Offices", 35, False),
                ("Pricing Quarterly SLA Retainers for Solar, ICT & Generators", 35, False),
                ("Building Referral Loops & Verified QR Portfolio Proof", 30, False),
            ]),
        ],
    },
    # HEUTAGOGY (2 new deep courses -> 6 total)
    {
        "model": HeutagogicCourse, "mod_model": HeutagogicModule, "les_model": HeutagogicLesson,
        "slug": "heutagogy-card-5-forensics",
        "title": "Card 5: Cross-Domain Root-Cause Forensics & Reverse Engineering",
        "pillar": "Heutagogy", "tier": "tier_2", "is_free_tier": False, "level": "Advanced", "duration_hours": 42,
        "credential_awarded": "Tier 2 Heutagogy Systems Forensics & Diagnostics Certificate",
        "description": "Solve undocumented hardware, power, and software failures when manuals do not exist—using signal tracing, schematic reconstruction, and controlled fault injection.",
        "required_tools": "True-RMS Multimeter, Logic Analyzer / Oscilloscope, Datasheet Archive, Engineering Lab Notebook",
        "safety_guidelines": "Isolate mains voltage and discharge high-voltage capacitors before probing unfamiliar PCBs or power conversion stages.",
        "field_tips_summary": "When a fault crosses domains (e.g., dirty generator power crashing an inverter BMS and corrupting NVR storage), isolate power rails first before blaming firmware.",
        "extra": {"capstone_deliverable": "Complete Root-Cause Forensics Dossier & Reconstructed Block Diagram for an Undocumented System Failure", "prerequisite_experience": "Completion of at least one Tier 2 Vocational or Cybergogy track"},
        "modules": [
            ("First-Principles Boundary & Signal-Chain Mapping", "tier_1", [
                ("Dividing Unknown Systems into Power, Control & I/O Domains", 30, True),
                ("Reading IC Markings & Reconstructing Missing Schematics", 35, False),
                ("Binary Search Fault Isolation Under Time Constraints", 30, False),
            ]),
            ("Controlled Hypothesis Testing & Failure Reproduction", "tier_2", [
                ("Eliminating Intermittent Thermal & Load-Dependent Faults", 35, False),
                ("Distinguishing Primary Root Cause from Cascading Damage", 35, False),
                ("Logging Telemetry & Oscilloscope/Multimeter Evidence", 30, False),
            ]),
            ("Publishing Reproducible Field Bulletins", "tier_2", [
                ("Writing Field Trap Advisories for Peer Technicians", 30, False),
                ("Designing Preventive Protection Mods for Harsh Environments", 35, False),
                ("Peer Defense & Cross-Examination of Diagnostic Findings", 30, False),
            ]),
        ],
    },
    {
        "model": HeutagogicCourse, "mod_model": HeutagogicModule, "les_model": HeutagogicLesson,
        "slug": "heutagogy-card-6-hub-leadership",
        "title": "Card 6: Founding & Scaling a Self-Sustaining Community Technical Hub",
        "pillar": "Heutagogy", "tier": "tier_3", "is_free_tier": False, "level": "Advanced", "duration_hours": 48,
        "credential_awarded": "Tier 3 Heutagogy Hub Founder & Master Mentor QR Credential",
        "description": "Design, equip, govern, and finance a local vocational & digital training hub that blends free Tier 1 community access with paid commercial repair bays and donor cohorts.",
        "required_tools": "Hub Floorplan & Bench Layout, Equipment BOM Spreadsheet, Cohort Governance Charter, QR Audit Log",
        "safety_guidelines": "Enforce fire safety, electrical earthing, lock-out/tag-out (LOTO), and tool accountability across all shared hub benches.",
        "field_tips_summary": "Pair every training bench with a live commercial repair intake desk so apprentices learn on real client jobs while the workshop funds its own consumables.",
        "extra": {"capstone_deliverable": "Complete 12-Month Community Training Hub Blueprint, Equipment BOM & Sustainability Model", "prerequisite_experience": "Tier 2/3 mastery in any technical or educational discipline"},
        "modules": [
            ("Hybrid Hub Architecture: Training + Commercial Service", "tier_1", [
                ("Designing Safe Bench Zones for 10–25 Concurrent Learners", 30, True),
                ("Selecting High-ROI Shared Diagnostic Tools & Power Backup", 35, False),
                ("Balancing Free Tier 1 Access with Paid Tier 2/3 Cohorts", 30, False),
            ]),
            ("Apprenticeship Governance & Quality Assurance", "tier_2", [
                ("Peer-Mentorship Ladders & Senior Apprentice Roles", 30, False),
                ("Practical Competency Sign-Off & QR Credential Audits", 35, False),
                ("Preventing Tool Loss & Maintaining Bench Readiness", 30, False),
            ]),
            ("Institutional Partnerships & Multi-Hub Replication", "tier_3", [
                ("Structuring OEM Tool Sponsorships & NGO Cohort Vouchers", 35, False),
                ("Publishing Transparent Alumni Employment & Income Metrics", 35, False),
                ("Capstone Defense: 3-Year Hub Expansion Roadmap", 40, False),
            ]),
        ],
    },
    # ARTICULATION (2 new deep courses -> 6 total)
    {
        "model": ArticulationCourse, "mod_model": ArticulationModule, "les_model": ArticulationLesson,
        "slug": "articulation-tech-briefing",
        "title": "Articulation & Technical Briefing — Tier 2: Translating Complex Faults for Clients",
        "pillar": "Articulation", "tier": "tier_2", "is_free_tier": False, "level": "Intermediate", "duration_hours": 24,
        "credential_awarded": "Tier 2 Technical Client Communication & Quoting Certificate",
        "description": "Explain electrical, mechanical, medical, or software diagnostics in calm, jargon-free language so clients understand root causes and approve quotes without haggling.",
        "required_tools": "3-Part Diagnostic Brief Card, Voice Memo Recorder, Plain-Language Glossary Sheet",
        "safety_guidelines": "Never exaggerate hazards to pressure a client; state verified test readings and genuine safety risks honestly.",
        "field_tips_summary": "Use the Symptom → Verified Test Reading → Solution & Warranty structure in every client explanation to eliminate distrust.",
        "extra": {"track": "technical_briefing", "communication_focus": "Plain-language fault explanation, quote justification, and calm objection handling"},
        "modules": [
            ("Eliminating Jargon Without Losing Authority", "tier_1", [
                ("Replacing Technical Buzzwords with Clear Physical Analogies", 20, True),
                ("Pacing, Vocal Calmness & Pausing After Key Numbers", 25, False),
                ("Confirming Client Comprehension Without Condescension", 25, False),
            ]),
            ("The 3-Part Technical Quote Presentation", "tier_2", [
                ("Framing Problem, Tolerance Standard & Warranty Deliverable", 25, False),
                ("Explaining Why Cheap Parts Fail Early (Total Cost of Ownership)", 25, False),
                ("Handling Price Objections with Dignity & Firm Boundaries", 25, False),
            ]),
            ("Written & Voice-Note Client Updates", "tier_2", [
                ("Structuring 45-Second WhatsApp Audio Progress Updates", 20, False),
                ("Writing Clear Handover & Maintenance Instructions", 25, False),
                ("De-Escalating Frustrated Clients Professionally", 25, False),
            ]),
        ],
    },
    {
        "model": ArticulationCourse, "mod_model": ArticulationModule, "les_model": ArticulationLesson,
        "slug": "articulation-donor-advocacy",
        "title": "Articulation & Institutional Advocacy — Tier 3: Proposals, Grants & Stakeholder Pitches",
        "pillar": "Articulation", "tier": "tier_3", "is_free_tier": False, "level": "Advanced", "duration_hours": 30,
        "credential_awarded": "Tier 3 Institutional Advocacy & Stakeholder Pitch QR Credential",
        "description": "Write persuasive executive letters, defend project budgets before NGOs and institutional sponsors, and deliver concise 3-minute impact pitches.",
        "required_tools": "1-Page Executive Brief Template, Impact KPI Sheet, Audio Rehearsal Timer",
        "safety_guidelines": "Ensure every statistic, beneficiary count, and budget line item in proposals is 100% verifiable and auditable.",
        "field_tips_summary": "Decision-makers read the first 5 lines and the budget table first—lead with verified proof of work and measurable community outcomes.",
        "extra": {"track": "institutional_advocacy", "communication_focus": "Executive correspondence, donor/NGO budget defense, and high-stakes stakeholder interviews"},
        "modules": [
            ("Executive Letters & High-Response Emails", "tier_1", [
                ("Subject Lines & Opening Paragraphs That Get Read", 25, True),
                ("Presenting Evidence of Readiness Before Asking for Support", 25, False),
                ("Respectful, Firm Follow-Up Cadence for Institutions", 25, False),
            ]),
            ("Defending Budgets & Pro-Forma Proposals", "tier_2", [
                ("Connecting Every Line Item to Sustainability & Impact", 30, False),
                ("Answering Policy & Compliance Pushback Calmly", 30, False),
                ("Structuring Phase 1 vs. Phase 2 Rollout Arguments", 25, False),
            ]),
            ("Live Panel Interviews & 3-Minute Impact Pitches", "tier_3", [
                ("The 3-Minute Problem → Live Solution → Multiplier Pitch", 30, False),
                ("Vocal Projection, Posture & Composure Under Questioning", 30, False),
                ("Closing Meetings with Clear Next Actions & Timelines", 25, False),
            ]),
        ],
    },
]


class Command(BaseCommand):
    help = "Realigns misplaced vocational categories/tools and expands all 5 framework pillars with deep multi-module courses."

    @transaction.atomic
    def handle(self, *args, **options):
        # 1. Realign misplaced TradeCourse categories & tools
        cat_auto = TradeCategory.objects.filter(slug="automotive-mechatronics").first()
        cat_cctv = TradeCategory.objects.filter(slug="cctv-intercom-network-installation").first()
        cat_elec = TradeCategory.objects.filter(slug="electronics-iot").first()
        cat_dig = TradeCategory.objects.filter(slug="digital-literacy-windows-foundations").first()

        if cat_auto:
            TradeCourse.objects.filter(id=22).update(category=cat_auto)
        if cat_cctv:
            TradeCourse.objects.filter(id=21).update(category=cat_cctv)
            # Prevent duplicate CCTV card on homepage while keeping Tier 1 accessible in catalog
            TradeCourse.objects.filter(id=12).update(is_featured=False)
        if cat_elec:
            TradeCourse.objects.filter(id=20).update(category=cat_elec)
        if cat_dig:
            TradeCourse.objects.filter(id=19).update(
                category=cat_dig,
                required_tools="Windows 11 / Linux Desktop PC, LibreOffice / Microsoft Office Suite, Cloud Drive & Email Client, Antivirus & Password Manager, USB Flash Drive",
            )

        self.stdout.write(self.style.SUCCESS("Step 1: Realigned Automotive, CCTV, Drone, and Computer Basics categories/tools."))

        # 2. Expand Pedagogy, Andragogy, Heutagogy, Cybergogy & Articulation courses
        created_courses = 0
        created_lessons = 0

        for spec in EXPANSION_CATALOG:
            Model = spec["model"]
            ModModel = spec["mod_model"]
            LesModel = spec["les_model"]

            defaults = {
                "title": spec["title"],
                "pillar": spec["pillar"],
                "description": spec["description"],
                "tier": spec["tier"],
                "is_free_tier": spec["is_free_tier"],
                "credential_awarded": spec["credential_awarded"],
                "level": spec["level"],
                "language": "en",
                "duration_hours": spec["duration_hours"],
                "required_tools": spec["required_tools"],
                "safety_guidelines": spec["safety_guidelines"],
                "field_tips_summary": spec["field_tips_summary"],
                "course_glossary_overview": f"Core technical terms, operational standards, and verification metrics for {spec['title']}.",
                "is_featured": True,
                **spec["extra"],
            }

            for f in Model._meta.fields:
                if getattr(f, "max_length", None) and f.name in defaults and isinstance(defaults[f.name], str):
                    defaults[f.name] = defaults[f.name][:f.max_length]
            course, c_created = Model.objects.update_or_create(slug=spec["slug"][:50], defaults=defaults)
            if c_created:
                created_courses += 1

            for m_idx, (mod_title, mod_tier, lessons) in enumerate(spec["modules"], start=1):
                mod, _ = ModModel.objects.update_or_create(
                    course=course,
                    order=m_idx,
                    defaults={
                        "title": f"Module {m_idx}: {mod_title}",
                        "tier": mod_tier,
                        "summary": f"Structured practical mastery for {mod_title} within {spec['title']}.",
                    },
                )
                for l_idx, (les_title, mins, is_preview) in enumerate(lessons, start=1):
                    valid_les_fields = {f.name for f in LesModel._meta.fields}
                    les_defaults = {k: v for k, v in {
                            "title": f"{m_idx}.{l_idx} {les_title}",
                            "estimated_minutes": mins,
                            "is_free_preview": is_preview,
                            "learning_objectives": f"1. Define the operational standard for {les_title}.\n2. Execute the 10-step field workflow without supervision.\n3. Verify output quality against documented tolerance benchmarks.",
                            "why_it_matters": f"Mastering {les_title} prevents costly rework, builds verifiable client trust, and directly increases learner employability.",
                            "core_explanation": f"In {spec['pillar']}, {les_title} establishes a repeatable, evidence-based standard. Practitioners separate assumptions from verified readings, document every checkpoint, and align execution with real-world constraints.",
                            "visual_diagram_code": f"<svg viewBox='0 0 640 140' xmlns='http://www.w3.org/2000/svg'><rect x='10' y='20' width='180' height='90' rx='8' fill='#eef2ff' stroke='#4f46e5'/><text x='100' y='70' text-anchor='middle' font-size='13' font-family='sans-serif'>1. Scope &amp; Prep</text><line x1='190' y1='65' x2='230' y2='65' stroke='#4f46e5' stroke-width='2'/><rect x='230' y='20' width='180' height='90' rx='8' fill='#ecfdf5' stroke='#059669'/><text x='320' y='70' text-anchor='middle' font-size='13' font-family='sans-serif'>2. Execute Standard</text><line x1='410' y1='65' x2='450' y2='65' stroke='#059669' stroke-width='2'/><rect x='450' y='20' width='180' height='90' rx='8' fill='#fffbeb' stroke='#d97706'/><text x='540' y='70' text-anchor='middle' font-size='13' font-family='sans-serif'>3. Verify &amp; Log</text></svg>",
                            "step_by_step_guide": "\n".join([
                                f"Step {s}: Execute checkpoint {s} for {les_title} and record baseline measurements."
                                for s in range(1, 11)
                            ]),
                            "safety_and_traps": f"Common Trap: Skipping baseline verification before changing system parameters. Safety Rule: {spec['safety_guidelines']}",
                            "real_life_scenario": f"A practitioner in Aba/Owerri applies {les_title} during a live client/cohort engagement, documenting each step to prevent disputes and deliver verified results.",
                            "practice_activity": f"Complete the 10-step checklist for {les_title} using the required tools ({spec['required_tools']}) and log your verification reading.",
                            "checkpoint_questions": f"Q1: What is the first verification step before executing {les_title}?\nQ2: How do you prevent the primary field trap in {les_title}?",
                            "interactive_activity_hint": f"Review the 3-stage workflow diagram and test your checkpoint answers for {les_title}.",
                        }.items() if k in valid_les_fields}
                    _, l_created = LesModel.objects.update_or_create(
                        module=mod,
                        order=l_idx,
                        defaults=les_defaults,
                    )
                    if l_created:
                        created_lessons += 1

        self.stdout.write(self.style.SUCCESS(
            f"Step 2: Expanded framework pillars (+{created_courses} new courses, +{created_lessons} new 10-step lessons)."
        ))
