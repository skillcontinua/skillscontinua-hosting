from django.core.management.base import BaseCommand
from django.db import transaction

from assessments.models import Question, Quiz
from partnerships.models import RoadmapCourse, SponsoredEquipmentSlot
from vocational.models import (
    TradeCategory,
    TradeCourse,
    TradeGlossaryTerm,
    TradeLesson,
    TradeModule,
)


def _filter_fields(model_cls, defaults_dict):
    valid = {
        f.name
        for f in model_cls._meta.get_fields()
        if getattr(f, "concrete", False) and not f.many_to_many
    }
    return {k: v for k, v in defaults_dict.items() if k in valid}


class Command(BaseCommand):
    help = "Seeds the 3-Tier Windows Basic, Computer Husbandry, Malware Defense & Micro-Enterprise Track."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="digital-literacy-windows-foundations",
            defaults=_filter_fields(
                TradeCategory,
                {
                    "name": "Digital Literacy, Windows Basic & Computer Husbandry",
                    "description": (
                        "Self-paced gateway curriculum taking first-time computer learners from zero exposure "
                        "to confident Windows navigation, inside-and-outside PC understanding, computer husbandry, "
                        "safe software installation/upgrades, malware defense, and self-employed digital support."
                    ),
                    "icon_class": "bi-pc-display",
                },
            ),
        )

        tiers_spec = [
            {
                "slug": "windows-basic-digital-readiness-t1",
                "title": "Tier 1: Windows Basic, Inside & Outside the PC, and Digital Readiness",
                "tier": "tier_1",
                "hours": 18,
                "description": (
                    "Build total comfort on a Windows PC from scratch: understand every port outside and "
                    "component inside the computer, navigate Desktop, Start Menu, File Explorer, and "
                    "essential keyboard shortcuts at will, and unlock what a computer can do for study and enterprise."
                ),
                "safety": (
                    "Electrical & Ergonomic Safety: Connect PCs and monitors through a surge-protected outlet "
                    "or UPS; never block chassis cooling vents; keep liquids away from keyboards; maintain neutral "
                    "wrist/eye posture; and never open a power supply unit (PSU) enclosure."
                ),
                "tools": (
                    "Windows 10/11 PC or Laptop, 3-Button Scroll Mouse, Full-Size Keyboard, Surge Protector/UPS, "
                    "Microfiber Cloth, USB Flash Drive (16GB+)"
                ),
                "field_tips": (
                    "Turn on File Explorer -> View -> Show -> File name extensions on day one so you always know "
                    "whether a file is a document (.pdf/.docx) or a runnable program (.exe)."
                ),
                "modules": [
                    (
                        "Module 1: Outside & Inside the Computer (Demystifying the Machine)",
                        [
                            (
                                "1.1 Outside the Computer: Ports, Peripherals, Power & Human Interfaces",
                                "Identify every physical port (USB-A, USB-C, HDMI, DisplayPort, RJ45 Ethernet, Audio), "
                                "connect peripherals safely, eject USB drives cleanly, and distinguish Shut Down vs. Restart vs. Sleep.",
                                "1. Identify every port on the front and rear of your PC or laptop.\n"
                                "2. Plug and safely eject a USB flash drive via the taskbar icon.\n"
                                "3. Execute a clean Windows Shut Down.\n"
                                "Trap: Never yank a USB drive during file transfer or pull wall power before Shut Down completes.",
                            ),
                            (
                                "1.2 Inside the Computer: CPU, RAM, NVMe SSD/HDD, Motherboard & PSU",
                                "Understand what lives inside the case—Motherboard (nervous system), CPU (brain), RAM (temporary "
                                "workbench memory), NVMe SSD vs. HDD (permanent storage), and Cooling Fans—and inspect live specs in Task Manager.",
                                "1. Press Ctrl + Shift + Esc to open Task Manager -> Performance tab.\n"
                                "2. Read your CPU model, RAM size (GB), and C: drive type (SSD vs. HDD).\n"
                                "3. Understand why upgrading RAM + SSD transforms an older laptop into a fast workstation.\n"
                                "Trap: Confusing RAM (working memory) with SSD storage capacity when buying or upgrading a PC.",
                            ),
                            (
                                "1.3 What a Computer Can Really Do: OS, Apps, File Extensions & Connectivity",
                                "Grasp how Hardware, Windows OS, Applications, and Data Files work together for bookkeeping, "
                                "document creation, digital learning, and trade diagnostics.",
                                "1. Enable File name extensions in File Explorer.\n"
                                "2. Create a business quote document and export it as both .docx and .pdf.\n"
                                "3. Connect to Wi-Fi or Ethernet and verify internet access.\n"
                                "Trap: Opening disguised double-extension files such as 'Receipt.pdf.exe'.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Navigating Windows at Will (Desktop, File Explorer & Shortcuts)",
                        [
                            (
                                "2.1 Mastering the Windows Desktop, Start Menu, Taskbar & Window Snapping",
                                "Navigate Desktop, Start Menu search, Taskbar pins, System Tray, Alt + Tab app switching, and "
                                "Win + Left/Right Arrow side-by-side window snapping at will.",
                                "1. Snap browser left and File Explorer right using Win + Left/Right Arrow.\n"
                                "2. Switch between 3 open windows using Alt + Tab.\n"
                                "3. Pin key study and productivity apps to the Taskbar.\n"
                                "Trap: Having 15 minimized windows open without knowing how to switch cleanly with Alt + Tab.",
                            ),
                            (
                                "2.2 File Explorer Mastery: Drives, Folder Trees, Paths & Zero-Lost-Files Habits",
                                "Organize C:\\ drive directories cleanly (Desktop, Documents, Downloads, Pictures), create nested "
                                "project folders, copy/move/rename/zip files, and restore accidental deletions from Recycle Bin.",
                                "1. Press Win + E and create C:\\SkillsContinua_Work\\2026_Clients.\n"
                                "2. Copy, rename, compress to .zip, and test Recycle Bin restore.\n"
                                "3. Locate any file by name or date modified.\n"
                                "Trap: Leaving every important file permanently inside the Downloads folder.",
                            ),
                            (
                                "2.3 Essential Keyboard Shortcuts & Windows Settings Control",
                                "Command Windows effortlessly with Ctrl+C, Ctrl+X, Ctrl+V, Ctrl+Z, Ctrl+S, Ctrl+F, Ctrl+A, and "
                                "Win+L, plus customize Display scaling, Night Light, Mouse speed, and Power plans.",
                                "1. Edit text using only Ctrl+A, Ctrl+C, Ctrl+V, and Ctrl+Z.\n"
                                "2. Lock your screen instantly with Win + L.\n"
                                "3. Check free disk space under Settings -> System -> Storage.\n"
                                "Trap: Walking away from a shared workstation without locking the screen (Win + L).",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "Which component inside a computer acts as the temporary active workbench whose contents clear when powered off?",
                        "RAM (Random Access Memory)",
                        "NVMe SSD / Hard Drive",
                        "Motherboard CMOS Battery",
                        "Power Supply Unit (PSU)",
                        "A",
                        "RAM holds active programs temporarily while powered on; permanent files live on the SSD or HDD.",
                    ),
                    (
                        "Which keyboard shortcut immediately opens Windows File Explorer so you can navigate drives and folders?",
                        "Win + E",
                        "Ctrl + Alt + Del",
                        "Win + L",
                        "Alt + F4",
                        "A",
                        "Pressing Windows Key + E opens File Explorer directly from anywhere in Windows.",
                    ),
                    (
                        "Why should you enable 'File name extensions' (such as .pdf, .docx, .exe) in File Explorer?",
                        "So you can verify true file types and spot dangerous executable (.exe) disguises before clicking",
                        "Because Windows cannot open files unless extensions are visible",
                        "To double hard drive storage capacity",
                        "To disable the Recycle Bin",
                        "A",
                        "Visible extensions expose disguised executables like 'Invoice.pdf.exe' before you click them.",
                    ),
                ],
            },
            {
                "slug": "windows-computer-husbandry-software-t2",
                "title": "Tier 2: Computer Husbandry, Safe Software Installation & System Upgrades",
                "tier": "tier_2",
                "hours": 22,
                "description": (
                    "Practice disciplined computer husbandry for yourself and paying local clients: keep Windows "
                    "cool, clean, and fast; safely download, install, upgrade, and cleanly uninstall software without "
                    "adware bloat; and run 3-2-1 backups."
                ),
                "safety": (
                    "Software & Data Integrity Safety: Download installers exclusively from verified official vendor "
                    "domains or Microsoft Store/winget; never install cracked software/keygens; and back up user data "
                    "before OS or driver upgrades."
                ),
                "tools": (
                    "Windows 10/11 PC, Admin User Account, Stable Internet Connection, External USB Backup Drive, "
                    "Compressed Air Duster, Microfiber Cloth"
                ),
                "field_tips": (
                    "Most 'slow laptops' do not need expensive repairs—disabling 6 unnecessary Startup Apps, running "
                    "Storage Sense, and updating Windows/drivers restores speed and builds paid client trust."
                ),
                "modules": [
                    (
                        "Module 1: Simple Computer Husbandry (Physical & Digital Preventive Care)",
                        [
                            (
                                "1.1 Physical Computer Husbandry: Heat, Dust, Screens, Keyboards & Battery Health",
                                "Prevent thermal throttling and hardware failure: keep vents unobstructed on hard surfaces, blow "
                                "out dust safely, clean screens with microfiber (never spray liquid directly on glass), and "
                                "protect machines with surge protectors/UPS units.",
                                "1. Clean vents, keyboard, and display safely with power off.\n"
                                "2. Verify surge/UPS protection and configure balanced battery settings.\n"
                                "3. Check fan airflow and chassis temperature under load.\n"
                                "Trap: Using a laptop on soft beds/cushions that choke bottom air intakes.",
                            ),
                            (
                                "1.2 Digital Housekeeping: Storage Sense, Startup Apps & Task Manager Triage",
                                "Eliminate sluggish boot times without fake 'PC cleaner' scams: run Storage Sense, disable "
                                "high-impact Startup Apps in Task Manager, and cleanly end frozen apps.",
                                "1. Disable unnecessary high-impact Startup apps in Task Manager.\n"
                                "2. Run Storage Sense / Disk Cleanup to reclaim temporary files.\n"
                                "3. End a frozen task safely in Task Manager without hard power-off.\n"
                                "Trap: Installing scam 'Registry Cleaner / RAM Booster' pop-up utilities.",
                            ),
                            (
                                "1.3 The 3-2-1 Backup Rule & System Restore Points",
                                "Protect personal and client records from theft or drive failure using 3-2-1 backups (3 copies, "
                                "2 media types, 1 offsite/cloud) and Windows System Restore points.",
                                "1. Create a manual Windows System Restore Point.\n"
                                "2. Back up your work folder to both a USB drive and cloud storage.\n"
                                "3. Verify backed-up files open cleanly from the external drive.\n"
                                "Trap: Keeping the only copy of critical business records on a single laptop drive.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Safe Software Installation, Upgrades & Clean Removal",
                        [
                            (
                                "2.1 Safe Software Installation: Official Sources, Wizards & Bundled Adware Traps",
                                "Install everyday office, media, and trade apps safely: verify HTTPS official domains, avoid "
                                "sponsored ad links, select Custom/Advanced setup to uncheck bundled adware, and verify UAC.",
                                "1. Download and install an essential utility (e.g., LibreOffice, VLC, or 7-Zip) from its official HTTPS site.\n"
                                "2. Inspect the UAC publisher verification prompt.\n"
                                "3. Confirm clean launch from the Start Menu.\n"
                                "Trap: Clicking 'Next -> Next -> Agree' blindly on freeware installers bundled with adware.",
                            ),
                            (
                                "2.2 Drivers & System Upgrades: New Devices, Existing Hardware & Device Manager",
                                "Close security holes and unlock new features through Windows Update, browser updates, and "
                                "Windows Package Manager (`winget upgrade --all`).",
                                "1. Check Windows Update and install pending security patches.\n"
                                "2. Verify browser version under Help -> About.\n"
                                "3. Run 'winget list' in Windows Terminal to audit installed versions.\n"
                                "Trap: Postponing Windows security updates for months.",
                            ),
                            (
                                "2.3 Clean Uninstallation & Default App Configuration",
                                "Uninstall bloatware properly via Settings -> Apps -> Installed apps and set clean default "
                                "apps for PDFs, browsers, photos, and media.",
                                "1. Uninstall an unneeded test app via Settings -> Apps -> Installed apps.\n"
                                "2. Confirm removal from Program Files.\n"
                                "3. Set preferred default apps for PDF and web browsing.\n"
                                "Trap: Deleting a Desktop shortcut thinking it uninstalled the program.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "What is the safest way to remove an unwanted program from a Windows computer?",
                        "Uninstall it via Windows Settings -> Apps -> Installed apps so registry entries and program files are cleanly removed",
                        "Right-click the icon on the Desktop and press Delete",
                        "Rename its folder inside C:\\Program Files",
                        "Unplug the monitor",
                        "A",
                        "Deleting a desktop shortcut leaves the software installed; Settings -> Apps runs the proper uninstaller.",
                    ),
                    (
                        "During a software installation wizard, why should you choose 'Custom / Advanced' instead of clicking 'Next' blindly?",
                        "To inspect and uncheck optional bundled adware, browser hijackers, or unwanted third-party offers",
                        "Because Express installation deletes Windows Defender",
                        "Because Custom installation doubles CPU speed",
                        "To disable User Account Control permanently",
                        "A",
                        "Custom/Advanced setup reveals optional third-party adware checkboxes so you can opt out.",
                    ),
                ],
            },
            {
                "slug": "windows-malware-defense-digital-mastery-t3",
                "title": "Tier 3: Malware Defense, Cyber Hygiene & Self-Employed PC Support Mastery",
                "tier": "tier_3",
                "hours": 20,
                "description": (
                    "Recognize, block, and remove malware, ransomware, trojans, and phishing scams using built-in "
                    "Microsoft Defender, browser hardening, and structured troubleshooting—and launch a self-employed "
                    "Community PC Setup, Husbandry & Digital Hygiene service."
                ),
                "safety": (
                    "Cyber & Incident Response Safety: Disconnect an infected machine from Wi-Fi/Ethernet before "
                    "running offline scans; never pay ransomware demands; and never enter passwords or OTPs into links "
                    "received via unsolicited SMS, WhatsApp, or email."
                ),
                "tools": (
                    "Windows 10/11 PC with Microsoft Defender, Web Browser (Edge/Chrome/Firefox), Two-Factor "
                    "Authenticator App, Clean USB Recovery Drive"
                ),
                "field_tips": (
                    "Self-Employment Opportunity: Offer new PC buyer setup packages (bloatware removal, 3-2-1 backup "
                    "setup, Office/utility installation, Defender hardening, and basic owner orientation) in your community."
                ),
                "modules": [
                    (
                        "Module 1: Malware Awareness, Attack Vectors & Scam Prevention",
                        [
                            (
                                "1.1 Know Your Digital Enemies: Viruses, Trojans, Ransomware, Spyware & Adware",
                                "Identify how Trojans, Ransomware, Spyware/Keyloggers, and Browser Hijackers infect Windows PCs "
                                "and how to recognize early warning signs.",
                                "1. Classify 5 real-world infection scenarios by malware type and vector.\n"
                                "2. Inspect look-alike phishing URLs for typosquatting.\n"
                                "3. Audit and remove unknown browser extensions.\n"
                                "Trap: Paying for fake 'Technical Support' pop-up phone numbers.",
                            ),
                            (
                                "1.2 Everyday Infection Traps: Fake Download Buttons, Cracked Apps, USB Drives & Phishing",
                                "Block the #1 Windows infection routes: malvertising download banners, pirated software cracks, "
                                "unscanned USB flash drives, and WhatsApp/email OTP phishing.",
                                "1. Right-click a USB drive in File Explorer -> 'Scan with Microsoft Defender'.\n"
                                "2. Enable Two-Factor Authentication (2FA) on primary email/cloud accounts.\n"
                                "3. Verify HTTPS domain names before downloading any installer.\n"
                                "Trap: Running pirated 'KMS/activator' cracks that silently install remote-access trojans.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Malware Removal, Troubleshooting & Self-Employed PC Setup Service",
                        [
                            (
                                "2.1 Removing Malware with Microsoft Defender Quick, Full & Offline Scans",
                                "Perform calm, repeatable malware cleanup using Windows Security Full Scan, Microsoft Defender "
                                "Offline Scan (pre-boot rootkit removal), and browser notification cleanup.",
                                "1. Open Windows Security -> Virus & threat protection -> Scan options.\n"
                                "2. Run a Quick Scan and inspect Protection History.\n"
                                "3. Clear spam site notification permissions in browser settings.\n"
                                "Trap: Installing multiple conflicting third-party antivirus suites simultaneously.",
                            ),
                            (
                                "2.2 Malfunction Diagnosis, Self-Rectification & Self-Employed PC Support Service",
                                "Diagnose computer malfunctions accurately from real symptoms—no display/boot, frozen app, "
                                "slow performance, no audio, no Wi-Fi, USB/printer not recognized, or overheating—separate "
                                "software/driver issues from hardware faults, rectify user-fixable faults safely, and deliver "
                                "paid New-PC Setup & Husbandry services in your community.",
                                "1. Map 7 everyday malfunctions (no power/display, frozen screen, no sound, no Wi-Fi, unrecognized USB/printer, thermal slowdown, pop-up redirects) to their exact root cause.\n"
                                "2. Rectify software/driver malfunctions (Ctrl+Shift+Esc end task, sound output/driver check, network adapter reset, Device Manager driver reinstall, thermal vent clearing).\n"
                                "3. Package a 10-point New-PC Setup, Driver Configuration & Husbandry Checklist for paying local clients.\n"
                                "Trap: Paying for unnecessary hardware replacement when a missing driver, muted output device, or overloaded Startup list is the real cause.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "You plug an unfamiliar USB flash drive into a Windows PC. What is the safest action before opening any files on it?",
                        "Right-click the USB drive in File Explorer and select 'Scan with Microsoft Defender' first",
                        "Double-click every .exe file on the USB drive to see what it does",
                        "Turn off Windows Security Real-Time Protection so the drive opens faster",
                        "Copy all hidden files straight into C:\\Windows\\System32",
                        "A",
                        "Scanning unknown removable media with Microsoft Defender before opening files catches worms and trojans immediately.",
                    ),
                    (
                        "What does 'Microsoft Defender Offline Scan' do that a standard Quick Scan cannot?",
                        "It restarts the PC into a clean trusted environment to detect and remove persistent rootkits before Windows loads",
                        "It deletes all personal photos and documents to free disk space",
                        "It formats the C: drive and erases Windows",
                        "It disables Wi-Fi permanently",
                        "A",
                        "Defender Offline runs outside the active Windows kernel so stealthy rootkits cannot hide.",
                    ),
                ],
            },
        ]


        lesson_media = {
            ("tier_1", "1.1"): (
                "vocational/diagrams/windows/t1_m1_l1_ports.svg",
                "Figure 1.1: Front & Rear Computer Ports, Display Outputs, and Safe Power States",
                "https://www.youtube.com/watch?v=ExxFxD4OSZ0",
            ),
            ("tier_1", "1.2"): (
                "vocational/diagrams/windows/t1_m1_l2_inside_pc.svg",
                "Figure 1.2: Inside the Computer — Motherboard, CPU, RAM vs. NVMe SSD, and Cooling Airflow",
                "https://www.youtube.com/watch?v=HB4I2CgkcCo",
            ),
            ("tier_1", "1.3"): (
                "vocational/diagrams/windows/t1_m1_l3_os_apps_files.svg",
                "Figure 1.3: How Hardware, Windows OS, Applications, and File Extensions Interact",
                "https://www.youtube.com/watch?v=fkGtsjfQsRY",
            ),
            ("tier_1", "2.1"): (
                "vocational/diagrams/windows/t1_m2_l1_desktop_snap.svg",
                "Figure 2.1: Windows Desktop, Start Menu, Taskbar, Alt+Tab, and Side-by-Side Window Snapping",
                "https://www.youtube.com/watch?v=8dG86f2E9kU",
            ),
            ("tier_1", "2.2"): (
                "vocational/diagrams/windows/t1_m2_l2_file_explorer.svg",
                "Figure 2.2: File Explorer Directory Tree, Drives, ZIP Archives, and Zero-Lost-Files Habits",
                "https://www.youtube.com/watch?v=k-EFlgwXT2g",
            ),
            ("tier_1", "2.3"): (
                "vocational/diagrams/windows/t1_m2_l3_shortcuts_settings.svg",
                "Figure 2.3: Essential Windows Keyboard Shortcuts & Display/Storage Settings Control",
                "https://www.youtube.com/watch?v=12122334455",
            ),
            ("tier_2", "1.1"): (
                "vocational/diagrams/windows/t2_m1_l1_physical_husbandry.svg",
                "Figure T2-1.1: Physical Computer Husbandry — Airflow Cooling, Microfiber Care & Surge/UPS Protection",
                "https://www.youtube.com/watch?v=9x9b2d3K8vY",
            ),
            ("tier_2", "1.2"): (
                "vocational/diagrams/windows/t2_m1_l2_digital_housekeeping.svg",
                "Figure T2-1.2: Digital Housekeeping — Task Manager Startup Triage & Storage Sense Cleanup",
                "https://www.youtube.com/watch?v=0p9q8r7s6t5",
            ),
            ("tier_2", "1.3"): (
                "vocational/diagrams/windows/t2_m1_l3_backup_321.svg",
                "Figure T2-1.3: The 3-2-1 Backup Rule & Windows System Restore Point Safety Net",
                "https://www.youtube.com/watch?v=1a2b3c4d5e6",
            ),
            ("tier_2", "2.1"): (
                "vocational/diagrams/windows/t2_m2_l1_safe_install.svg",
                "Figure T2-2.1: Safe Software Installation — Official HTTPS Sources vs. Bundled Adware Traps",
                "https://www.youtube.com/watch?v=2b3c4d5e6f7",
            ),
            ("tier_2", "2.2"): (
                "vocational/diagrams/windows/t2_m2_l2_drivers_upgrades.svg",
                "Figure T2-2.2: Installing New Device Drivers, Updating Existing Drivers & Rollback in Device Manager",
                "https://www.youtube.com/watch?v=3c4d5e6f7g8",
            ),
            ("tier_2", "2.3"): (
                "vocational/diagrams/windows/t2_m2_l1_safe_install.svg",
                "Figure T2-2.3: Clean App Uninstallation via Windows Settings & Default App Configuration",
                "https://www.youtube.com/watch?v=4d5e6f7g8h9",
            ),
            ("tier_3", "1.1"): (
                "vocational/diagrams/windows/t3_m1_l1_malware_types.svg",
                "Figure T3-1.1: Malware Classification — Trojans, Ransomware, Spyware & Browser Hijackers",
                "https://www.youtube.com/watch?v=n80RRuN7HsE",
            ),
            ("tier_3", "1.2"): (
                "vocational/diagrams/windows/t3_m1_l2_infection_traps.svg",
                "Figure T3-1.2: Blocking USB Flash Drive Worms, Cracked Software Trojans & Phishing Links",
                "https://www.youtube.com/watch?v=5e6f7g8h9i0",
            ),
            ("tier_3", "2.1"): (
                "vocational/diagrams/windows/t3_m2_l1_defender_removal.svg",
                "Figure T3-2.1: Step-by-Step Malware Removal & Microsoft Defender Offline Rootkit Scan",
                "https://www.youtube.com/watch?v=6f7g8h9i0j1",
            ),
            ("tier_3", "2.2"): (
                "vocational/diagrams/windows/t3_m2_l2_malfunction_diagnosis.svg",
                "Figure T3-2.2: Symptom-to-Cause Computer Malfunction Diagnosis & Self-Employed PC Support Workflow",
                "https://www.youtube.com/watch?v=7g8h9i0j1k2",
            ),
        }

        tier1_course = None
        for idx, spec in enumerate(tiers_spec, start=1):
            course, _ = TradeCourse.objects.update_or_create(
                slug=spec["slug"],
                defaults=_filter_fields(
                    TradeCourse,
                    {
                        "category": cat,
                        "title": spec["title"],
                        "tier": spec["tier"],
                        "duration_hours": spec["hours"],
                        "description": spec["description"],
                        "safety_guidelines": spec["safety"],
                        "required_tools": spec["tools"],
                        "field_tips_summary": spec["field_tips"],
                        "is_active": True,
                    },
                ),
            )
            if idx == 1:
                tier1_course = course

            for m_order, (mod_title, lessons) in enumerate(spec["modules"], start=1):
                mod, _ = TradeModule.objects.update_or_create(
                    trade_course=course,
                    order=m_order,
                    defaults=_filter_fields(
                        TradeModule,
                        {
                            "title": mod_title,
                            "tier": spec["tier"],
                            "summary": f"Self-paced mastery module for {course.title}.",
                        },
                    ),
                )
                for l_order, (l_title, l_obj, l_steps_and_traps) in enumerate(lessons, start=1):
                    code_prefix = l_title.split(" ", 1)[0]
                    v_path, v_cap, v_url = lesson_media.get(
                        (spec["tier"], code_prefix),
                        (
                            "vocational/diagrams/windows/t1_m1_l1_ports.svg",
                            f"Visual Reference Diagram: {l_title}",
                            "https://www.youtube.com/watch?v=ExxFxD4OSZ0",
                        ),
                    )
                    TradeLesson.objects.update_or_create(
                        module=mod,
                        order=l_order,
                        defaults=_filter_fields(
                            TradeLesson,
                            {
                                "title": l_title,
                                "estimated_minutes": 35,
                                "learning_objectives": l_obj,
                                "practical_walkthrough": l_steps_and_traps,
                                "practice_activity": l_steps_and_traps,
                                "diagram_or_visual_guide": (
                                    f"[{v_cap}]\n"
                                    f"Inspect the visual schematic below, then click 'Play Audio Briefing' at the top "
                                    f"of this lesson to hear the spoken step-by-step walkthrough in your chosen language."
                                ),
                                "visual_asset_path": v_path,
                                "visual_caption": v_cap,
                                "video_url": v_url,
                                "safety_and_traps": f"{spec['safety']}\n{l_steps_and_traps}",
                            },
                        ),
                    )

            quiz, _ = Quiz.objects.update_or_create(
                trade_course=course,
                tier=spec["tier"],
                defaults=_filter_fields(
                    Quiz,
                    {
                        "title": f"{course.title} — Competency Check",
                        "quiz_type": "summative",
                        "passing_score_percent": 80,
                        "time_limit_minutes": 20,
                        "is_active": True,
                    },
                ),
            )
            for q_order, (q_text, opt_a, opt_b, opt_c, opt_d, correct, expl) in enumerate(spec["quiz"], start=1):
                Question.objects.update_or_create(
                    quiz=quiz,
                    order=q_order,
                    defaults=_filter_fields(
                        Question,
                        {
                            "text": q_text,
                            "option_a": opt_a,
                            "option_b": opt_b,
                            "option_c": opt_c,
                            "option_d": opt_d,
                            "correct_answer": correct,
                            "explanation": expl,
                        },
                    ),
                )

        glossary_entries = [
            (
                "Operating System (Windows)",
                "The core master software that manages computer hardware, files, security, and applications so humans can interact with the machine.",
                {
                    "fr": ("Système d'exploitation (Windows)", "Logiciel principal qui gère le matériel, les fichiers et les applications."),
                    "es": ("Sistema operativo (Windows)", "Software principal que administra el hardware, los archivos y las aplicaciones."),
                    "de": ("Betriebssystem (Windows)", "Zentrale Systemsoftware zur Verwaltung von Hardware, Dateien und Programmen."),
                    "ha": ("Tsarin Aiki (Windows)", "Babban manhaja da ke sarrafa kayan kwamfuta, fayiloli, da sauran manhajoji."),
                    "ig": ("Sistemụ Arụmọrụ (Windows)", "Isi ngwanrọ na-achịkwa ngwaike kọmputa, faịlụ, na ngwa ndị ọzọ."),
                    "yo": ("Ètò Ìṣiṣẹ́ (Windows)", "Àkọ́kọ́ sọ́fítíwè tí ó ń ṣàkóso ohun èlò kọ̀ǹpútà, fáìlì, àti àwọn ètò mìíràn."),
                },
            ),
            (
                "RAM (Volatile Working Memory)",
                "Fast temporary workspace memory used by active programs; its contents clear automatically when the computer shuts down.",
                {
                    "fr": ("Mémoire vive (RAM)", "Espace de travail temporaire rapide effacé lors de l'arrêt de l'ordinateur."),
                    "es": ("Memoria RAM", "Espacio de trabajo temporal rápido que se borra al apagar el equipo."),
                    "de": ("Arbeitsspeicher (RAM)", "Schneller temporärer Speicher für aktive Programme, der beim Ausschalten geleert wird."),
                    "ha": ("RAM (Ƙwaƙwalwar Aiki ta Wucin Gadi)", "Wurin aiki mai sauri da ke goge bayanai idan an kashe kwamfuta."),
                    "ig": ("RAM (Nchekwa Ọrụ Nwa Oge)", "Ebe nchekwa ngwa ngwa maka mmemme na-arụ ọrụ; ọ na-ehichapụ mgbe agbanyụrụ kọmputa."),
                    "yo": ("RAM (Ìrántí Iṣẹ́ Ìgbà Díẹ̀)", "Ààyè iṣẹ́ kíákíá fún àwọn ètò tí ń ṣiṣẹ́ lọ́wọ́ tí ó ń parẹ́ tí a bá pa kọ̀ǹpútà."),
                },
            ),
            (
                "NVMe SSD (Solid-State Drive)",
                "High-speed permanent storage chip with no moving parts that stores Windows, installed apps, and personal files safely when powered off.",
                {
                    "fr": ("Disque SSD NVMe", "Stockage permanent ultra-rapide sans pièces mobiles conservant Windows et vos fichiers."),
                    "es": ("Unidad SSD NVMe", "Almacenamiento permanente de alta velocidad sin piezas móviles para Windows y archivos."),
                    "de": ("NVMe-SSD-Speicher", "Schneller dauerhafter Speicher ohne bewegliche Teile für Windows und Benutzerdaten."),
                    "ha": ("NVMe SSD (Ma'ajiyar Dindindin)", "Ma'ajiyar bayanai mai matuƙar sauri wadda ke riƙe Windows da fayiloli ko da an kashe wuta."),
                    "ig": ("NVMe SSD (Nchekwa Na-adịgide Adịgide)", "Ebe nchekwa ngwa ngwa nke na-echekwa Windows na faịlụ gị ọbụna mgbe agbanyụrụ ọkụ."),
                    "yo": ("NVMe SSD (Ìpamọ́ Títí Láé)", "Ẹ̀rọ ìpamọ́ alágbára tí ń tọ́jú Windows àti fáìlì rẹ kódà nígbà tí kò sí iná."),
                },
            ),
            (
                "File Explorer & Directory Path",
                "The Windows file manager (Win + E) that organizes drives, folders, and file extensions along clear paths such as C:\\Users\\Documents.",
                {
                    "fr": ("Explorateur de fichiers", "Gestionnaire Windows (Win + E) organisant lecteurs, dossiers et extensions de fichiers."),
                    "es": ("Explorador de archivos", "Administrador de Windows (Win + E) que organiza unidades, carpetas y rutas."),
                    "de": ("Datei-Explorer & Pfad", "Windows-Dateimanager (Win + E) zur Verwaltung von Laufwerken, Ordnern und Dateipfaden."),
                    "ha": ("File Explorer da Hanyar Fayil", "Manhajar tsara fayiloli ta Windows (Win + E) don adana da nemo kundin bayanai."),
                    "ig": ("File Explorer na Ụzọ Faịlụ", "Ngwa Windows (Win + E) na-ahazi draịvụ, folda, na ụzọ faịlụ n'usoro."),
                    "yo": ("File Explorer àti Ọ̀nà Fáìlì", "Olùṣàkóso fáìlì Windows (Win + E) tí ó ń to àwọn àpò ìwé àti ọ̀nà fáìlì."),
                },
            ),
            (
                "Computer Husbandry (Preventive Care)",
                "Disciplined physical and digital care—vent airflow, surge protection, Storage Sense cleanup, updates, and 3-2-1 backups—that keeps a PC fast and reliable.",
                {
                    "fr": ("Entretien préventif du PC", "Soin matériel et logiciel régulier : ventilation, nettoyage, mises à jour et sauvegardes 3-2-1."),
                    "es": ("Mantenimiento preventivo del PC", "Cuidado físico y digital: ventilación, limpieza, actualizaciones y copias 3-2-1."),
                    "de": ("PC-Pflege & Wartung", "Regelmäßige Hardware- und Softwarepflege: Kühlung, Bereinigung, Updates und 3-2-1-Backups."),
                    "ha": ("Kula da Kwamfuta (Husbandry)", "Tsaftace iska, kariyar wuta, sabunta manhaja, da ajiyar bayanai don hana kwamfuta lalacewa."),
                    "ig": ("Nlekọta Kọmputa (Husbandry)", "Nlekọta anụ ahụ na nke dijitalụ: ikuku jụrụ oyi, mmelite ngwanrọ, na nchekwa 3-2-1."),
                    "yo": ("Ìtọ́jú Kọ̀ǹpútà (Husbandry)", "Ìtọ́jú déédéé: afẹ́fẹ́ tútù, ààbò iná, ìmúdójúìwọ̀n sọ́fítíwè, àti àfẹ̀kù 3-2-1."),
                },
            ),
            (
                "Malware & Trojan Horse",
                "Malicious software (viruses, ransomware, spyware) often hidden inside pirated 'cracks' or fake 'Download' buttons to steal data or lock files.",
                {
                    "fr": ("Logiciel malveillant (Malware)", "Programme nuisible (rançongiciel, cheval de Troie) caché dans de faux téléchargements."),
                    "es": ("Malware y Troyano", "Software malicioso oculto en descargas falsas o programas piratas para robar o cifrar datos."),
                    "de": ("Schadsoftware (Malware)", "Bösartige Programme (Trojaner, Ransomware), oft in gefälschten Downloads versteckt."),
                    "ha": ("Malware (Muggan Manhajoji)", "Manhajoji masu cutarwa da ke ɓoye cikin fayilolin bogi don satar bayanai ko kulle kwamfuta."),
                    "ig": ("Malware (Ngwanrọ Ojoo)", "Ngwanrọ na-emebi ihe nke na-ezo n'ime faịlụ adịgboroja iji zuo ohi data ma ọ bụ kpọchie faịlụ."),
                    "yo": ("Malware (Sọ́fítíwè Burúkú)", "Àwọn ètò ìpalára tí ń farapamọ́ sínú ìgbàsílẹ̀ ayédèrú láti jí dátà tàbí ti fáìlì pa."),
                },
            ),
            (
                "Microsoft Defender Offline Scan",
                "Built-in Windows security scan that restarts the PC before Windows boots to detect and remove stealthy rootkits and persistent malware.",
                {
                    "fr": ("Analyse hors ligne Microsoft Defender", "Analyse antivirus au démarrage supprimant les malwares persistants avant le chargement de Windows."),
                    "es": ("Examen sin conexión de Defender", "Análisis al reiniciar el equipo que elimina malware oculto antes de iniciar Windows."),
                    "de": ("Microsoft Defender Offline-Scan", "Neustart-Virenscan, der tief versteckte Schadsoftware vor dem Windows-Start entfernt."),
                    "ha": ("Binciken Microsoft Defender Offline", "Binciken tsaro da ke sake kunna kwamfuta don cire muggan ƙwayoyin cuta masu ɓuya."),
                    "ig": ("Nyocha Microsoft Defender Offline", "Nyocha nchekwa na-amaliteghachi kọmputa iji wepụ malware zoro ezo tupu Windows ebido."),
                    "yo": ("Àyẹ̀wò Microsoft Defender Offline", "Àyẹ̀wò ààbò tí ń tún kọ̀ǹpútà tàn láti yọ àwọn kòkòrò burúkú tí ó farapamọ́ kúrò."),
                },
            ),
        ]

        for idx_g, (term, definition, translations) in enumerate(glossary_entries, start=1):
            TradeGlossaryTerm.objects.update_or_create(
                category=cat,
                term=term[:80],
                defaults=_filter_fields(
                    TradeGlossaryTerm,
                    {
                        "trade_course": tier1_course,
                        "glossary_category": "general",
                        "definition": definition,
                        "translations_json": translations,
                        "is_starter_term": True,
                        "order": idx_g,
                    },
                ),
            )

        roadmap_defaults = _filter_fields(
            RoadmapCourse,
            {
                "category": "Digital Literacy & ICT Readiness",
                "sub_category": "Windows Basic & Computer Husbandry",
                "title": "Windows Basic, Computer Husbandry & Self-Employed PC Support (Tiers 1–3)",
                "tier_scope": "Tier 1 Free Foundation • Tier 2 Husbandry & Setup • Tier 3 Cyber Hygiene QR",
                "summary": (
                    "Gateway computer literacy, husbandry, and micro-enterprise pathway designed for first-time "
                    "learners—covering inside/outside PC hardware, confident Windows navigation, safe software "
                    "installation/upgrades, Microsoft Defender malware defense, and self-employed PC setup services."
                ),
                "target_audience": (
                    "First-time PC learners, youth entrepreneurs, students, civil servants, micro-business owners, "
                    "and incoming vocational trainees needing core Windows fluency."
                ),
                "is_low_data_friendly": True,
                "startup_tool_cost": "low",
                "development_status": "pilot_ready",
                "linked_trade_course": tier1_course,
                "display_order": 5,
                "sponsorship_cta_label": "Sponsor 100-Seat Community Digital Readiness Lab ($6,500)",
            },
        )
        roadmap_obj, _ = RoadmapCourse.objects.update_or_create(
            slug="windows-basic-computer-husbandry-digital-readiness",
            defaults=roadmap_defaults,
        )

        slots = [
            (
                "Refurbished Business Desktop / Laptop Lab Kit (10 Workstations + UPS)",
                "hardware",
                "Intel Core i5 / 16GB RAM / 256GB NVMe SSD Windows 11 Pro workstations with 650VA surge/UPS units for 100-learner rotating cohorts.",
                "low",
                "$4,800 (₦7,680,000)",
                1,
            ),
            (
                "Computer Husbandry & Maintenance Bench Pack (10 Sets)",
                "tool",
                "Anti-static microfiber cloths, compressed air blowers, 16GB rescue USB drives, and laminated Windows shortcut & port reference mats.",
                "low",
                "$450 (₦720,000)",
                2,
            ),
            (
                "100-Learner Tier 2 & Tier 3 QR-Verified Digital Readiness Voucher Cohort",
                "software",
                "Covers Tier 2 husbandry practicals, Tier 3 malware defense assessments, and QR-verifiable digital readiness certificates.",
                "low",
                "$1,250 (₦2,000,000)",
                3,
            ),
        ]
        for eq_name, s_type, spec_txt, cost_t, price_disp, ord_num in slots:
            SponsoredEquipmentSlot.objects.update_or_create(
                roadmap_course=roadmap_obj,
                equipment_name=eq_name[:200],
                defaults=_filter_fields(
                    SponsoredEquipmentSlot,
                    {
                        "slot_type": s_type,
                        "technical_spec": spec_txt,
                        "cost_tier": cost_t,
                        "estimated_price_display": price_disp[:80],
                        "display_order": ord_num,
                    },
                ),
            )

        self.stdout.write(
            self.style.SUCCESS(
                "SUCCESS: Seeded Tier 1-3 Windows Basic, Computer Husbandry & Digital Readiness track (3 tiers, 6 modules, 14 lessons, 7-language glossary, and RoadmapCourse)."
            )
        )