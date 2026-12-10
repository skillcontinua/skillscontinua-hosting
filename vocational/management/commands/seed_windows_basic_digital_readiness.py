from django.core.management.base import BaseCommand
from django.db import transaction

from assessments.models import Quiz, QuizQuestion
from partnerships.models import RoadmapCourse, SponsoredEquipmentSlot
from vocational.models import (
    CourseModule,
    TradeCategory,
    TradeCourse,
    TradeGlossaryTerm,
    TradeLesson,
)


class Command(BaseCommand):
    help = "Seeds the 3-Tier Windows Basic, Computer Husbandry & Digital Readiness Foundation Track."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="digital-literacy-windows-foundations",
            defaults={
                "name": "Digital Literacy & Windows Computing Foundations",
                "description": (
                    "Gateway self-paced curriculum taking absolute beginners from zero computer exposure "
                    "to confident Windows navigation, inside-and-outside hardware understanding, computer "
                    "husbandry, safe software installation/upgrades, and malware defense."
                ),
                "icon_class": "bi-pc-display",
            },
        )

        tiers_spec = [
            {
                "slug": "windows-basic-digital-readiness-t1",
                "title": "Tier 1: Windows Basic, Inside & Outside the PC, and Digital Readiness",
                "tier": "tier_1",
                "hours": 18,
                "summary": (
                    "Build total comfort on a Windows PC from scratch: understand every port outside and "
                    "component inside the computer, navigate Desktop, Start Menu, File Explorer, and "
                    "essential keyboard shortcuts at will, and unlock what a computer can do for work and study."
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
                "modules": [
                    (
                        "Module 1: Outside & Inside the Computer (Demystifying the Machine)",
                        [
                            (
                                "1.1 Outside the Computer: Ports, Peripherals, Power & Human Interfaces",
                                "Understand how a computer talks to the human world: monitor (HDMI/DisplayPort), "
                                "keyboard, mouse/touchpad, USB-A vs. USB-C ports, Ethernet (RJ45) vs. Wi-Fi, audio jacks, "
                                "and safe power-on / clean Shut Down vs. Restart vs. Sleep states.",
                                "Input Devices, Output Devices, USB-A/USB-C, HDMI/DisplayPort, RJ45 Ethernet, Clean Shutdown",
                                "1. Identify every port on the front and rear of your PC or laptop without guessing.\n"
                                "2. Plug and safely eject a USB flash drive using the taskbar 'Safely Remove Hardware' icon.\n"
                                "3. Execute a proper Windows Shut Down (not just closing the lid or pulling the wall plug).",
                            ),
                            (
                                "1.2 Inside the Computer: CPU, RAM, SSD/HDD Storage, Motherboard & PSU",
                                "Look inside the case without fear: the Motherboard (the nervous system), CPU (the brain executing "
                                "instructions), RAM (temporary workbench memory cleared on reboot), SSD/NVMe vs. HDD (permanent "
                                "filing cabinet), GPU (graphics), and Cooling Fans.",
                                "CPU (Processor), RAM (Volatile Memory), NVMe SSD vs. HDD, Motherboard, BIOS/UEFI, Cooling Airflow",
                                "1. Open Windows Task Manager (Ctrl + Shift + Esc) -> Performance tab.\n"
                                "2. Read your exact CPU model, total RAM (GB), and C: drive type (SSD vs. HDD).\n"
                                "3. Explain in plain words why adding RAM speeds up multitasking while SSD capacity holds more files.",
                            ),
                            (
                                "1.3 What a Computer Can Really Do: Operating Systems, Apps, Files & Networks",
                                "Grasp the four-layer stack: Hardware -> Operating System (Windows) -> Applications (Browser, "
                                "Word Processor, Spreadsheet, Media, Trade Simulators) -> Your Data Files. Discover how local files, "
                                "USB drives, and the Internet work together.",
                                "Operating System (Windows), Application Software, File Extensions (.docx, .pdf, .xlsx, .exe, .zip), Cloud vs. Local Storage",
                                "1. Enable 'File name extensions' in File Explorer -> View -> Show.\n"
                                "2. Create a document, save it as both .docx and .pdf, and compare file sizes.\n"
                                "3. Connect to Wi-Fi or Ethernet and verify internet connectivity.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Navigating Windows at Will (Desktop, File Explorer & Shortcuts)",
                        [
                            (
                                "2.1 Mastering the Windows Desktop, Start Menu, Taskbar & Window Controls",
                                "Move smoothly across the Windows workspace: Desktop icons, Start Menu search, pinned Taskbar "
                                "apps, System Tray (clock, battery, network, volume), Minimize/Maximize/Snap windows side-by-side "
                                "(Win + Left/Right Arrow), and switching apps effortlessly (Alt + Tab).",
                                "Start Menu, Taskbar, System Tray, Window Snapping (Win + Arrows), Alt + Tab Multitasking",
                                "1. Snap a browser window to the left half of the screen and File Explorer to the right half.\n"
                                "2. Switch between three open apps using Alt + Tab without touching the mouse.\n"
                                "3. Pin your most-used study app to the Taskbar.",
                            ),
                            (
                                "2.2 File Explorer Mastery: Drives, Folder Trees, Paths & Zero-Lost-Files Habits",
                                "Stop losing documents in Downloads! Master C:\\ drive structure (Desktop, Documents, Downloads, "
                                "Pictures), create clean nested project folders, copy/move/rename/zip files, use Quick Access, "
                                "and recover mistakes from the Recycle Bin.",
                                "File Explorer (Win + E), Directory Path (C:\\Users\\...), Copy vs. Move, ZIP Archives, Recycle Bin",
                                "1. Press Win + E and create C:\\SkillsContinua_Practice\\2026_Projects.\n"
                                "2. Copy a file into the folder, rename it cleanly, compress it to .zip, and test Recycle Bin restore.\n"
                                "3. Search for a file by partial name and date modified.",
                            ),
                            (
                                "2.3 Essential Keyboard Shortcuts & Windows Settings Control",
                                "Double your speed and confidence: Ctrl+C (Copy), Ctrl+X (Cut), Ctrl+V (Paste), Ctrl+Z (Undo), "
                                "Ctrl+S (Save), Ctrl+F (Find), Ctrl+A (Select All), Win+L (Lock PC), and customizing Display scaling, "
                                "Night Light, Mouse speed, and Power settings.",
                                "Clipboard Shortcuts (Ctrl+C/X/V/Z), Win + L Screen Lock, Display Scaling, Power & Sleep Settings",
                                "1. Edit a paragraph using only Ctrl+A, Ctrl+C, Ctrl+V, and Ctrl+Z.\n"
                                "2. Adjust screen brightness/Night Light and lock your screen with Win + L.\n"
                                "3. Check available free storage in Settings -> System -> Storage.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "Which component inside a computer acts as the temporary active workbench whose contents are cleared when power is turned off?",
                        "RAM (Random Access Memory)",
                        "NVMe SSD / Hard Drive",
                        "Motherboard CMOS Battery",
                        "Power Supply Unit (PSU)",
                        "A",
                        "RAM holds active programs and open files temporarily while powered on; permanent files live on the SSD or HDD.",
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
                        "To double the hard drive storage capacity",
                        "To disable the Recycle Bin permanently",
                        "A",
                        "Visible extensions prevent malware disguised as 'Invoice.pdf.exe' from tricking you into running an executable program.",
                    ),
                ],
            },
            {
                "slug": "windows-computer-husbandry-software-t2",
                "title": "Tier 2: Computer Husbandry, Safe Software Installation & System Upgrades",
                "tier": "tier_2",
                "hours": 22,
                "summary": (
                    "Practice disciplined computer husbandry: keep Windows fast, clean, and cool; safely "
                    "download, install, upgrade, and cleanly uninstall everyday productivity and trade software "
                    "without adware bloat; and maintain reliable backups."
                ),
                "safety": (
                    "Software & Data Integrity Safety: Download installers exclusively from verified official vendor "
                    "domains or Microsoft Store/winget; never install cracked software/keygens; and back up irreplaceable "
                    "user folders before major OS or driver updates."
                ),
                "tools": (
                    "Windows 10/11 PC, Admin User Account, Stable Internet Connection, External USB Backup Drive, "
                    "Compressed Air Duster, Microfiber Cloth"
                ),
                "modules": [
                    (
                        "Module 1: Simple Computer Husbandry (Physical & Digital Preventive Care)",
                        [
                            (
                                "1.1 Physical Computer Husbandry: Heat, Dust, Screens, Keyboards & Battery Health",
                                "Extend a PC's lifespan by years: keep intake/exhaust vents clear on hard desks (never beds/pillows), "
                                "brush/blow dust safely, wipe screens with dry/lightly dampened microfiber (never spray liquid onto glass), "
                                "and protect laptops from power surges and deep battery drain.",
                                "Thermal Airflow, Vent Dusting, Surge/UPS Protection, Battery Charge Hygiene, Safe Screen Cleaning",
                                "1. Inspect laptop/desktop vents and clean keyboard/screen safely with power off.\n"
                                "2. Verify surge protector/UPS status and configure balanced battery/power settings.\n"
                                "3. Check CPU/disk temperatures and fan noise under normal load.",
                            ),
                            (
                                "1.2 Digital Housekeeping: Storage Sense, Startup Apps & Task Manager Triage",
                                "Keep Windows snappy without 'PC booster' scams: run Storage Sense / Disk Cleanup to clear temporary "
                                "files, disable unnecessary Startup Apps in Task Manager that slow boot time, and safely end a frozen "
                                "application without force-rebooting.",
                                "Storage Sense, Startup Impact (Task Manager), End Task vs. Hard Reboot, Temp File Cleanup",
                                "1. Open Task Manager -> Startup apps and disable 2 non-essential high-impact startup programs.\n"
                                "2. Run Storage Sense / Disk Cleanup and record how many MB/GB were reclaimed.\n"
                                "3. Practice cleanly terminating a non-responsive app via Task Manager.",
                            ),
                            (
                                "1.3 The 3-2-1 Backup Rule & System Restore Points",
                                "Never lose schoolwork, certificates, or business records to theft or drive failure: apply the 3-2-1 "
                                "backup habit (3 copies, 2 media types, 1 offsite/cloud) and create a Windows System Restore point "
                                "before major system changes.",
                                "3-2-1 Backup Strategy, External USB Backup, Cloud Sync (OneDrive/Google Drive), System Restore Point",
                                "1. Create a manual Windows System Restore Point.\n"
                                "2. Back up your C:\\SkillsContinua_Practice folder to both a USB drive and cloud storage.\n"
                                "3. Verify the backed-up file opens cleanly from the external drive.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Safe Software Installation, Upgrades & Clean Removal",
                        [
                            (
                                "2.1 Safe Software Installation: Official Sources, Installer Wizards & Bundled Adware Traps",
                                "Learn how software installation actually works: verify HTTPS official domains, avoid sponsored search "
                                "ads, read every installer wizard screen ('Custom/Advanced' vs. 'Express') to uncheck bundled toolbars, "
                                "and understand .exe vs. .msi vs. Microsoft Store packages.",
                                "Official Vendor URLs, .exe vs. .msi Installers, Custom Install Opt-Out, UAC (User Account Control)",
                                "1. Download and install an open-source utility (e.g., LibreOffice, VLC, or 7-Zip) from its official site.\n"
                                "2. Inspect the UAC prompt publisher signature before approving installation.\n"
                                "3. Verify the newly installed app launches from the Start Menu.",
                            ),
                            (
                                "2.2 Keeping Windows & Installed Software Upgraded (Windows Update & winget)",
                                "Outdated browsers and OS builds are the #1 entry point for attackers. Master Windows Update "
                                "scheduling, browser auto-updates, and using Windows Package Manager (`winget upgrade --all`) to "
                                "update installed apps cleanly in one command.",
                                "Windows Update, Security Patches, Browser Version Check, Windows Package Manager (winget)",
                                "1. Check Windows Update status and install pending security updates.\n"
                                "2. Open Chrome/Edge -> Help -> About to confirm the browser is on the latest build.\n"
                                "3. Run 'winget list' in Windows Terminal/Command Prompt to audit installed software versions.",
                            ),
                            (
                                "2.3 Clean Uninstallation & Default App Configuration",
                                "Remove unused bloatware properly through Settings -> Apps -> Installed apps (never by simply deleting "
                                "a desktop shortcut!), and configure default apps for PDFs, web links, photos, and videos.",
                                "Settings -> Apps -> Installed Apps, Clean Uninstaller vs. Shortcut Deletion, Default File Associations",
                                "1. Uninstall a test/unneeded utility cleanly via Settings -> Apps -> Installed apps.\n"
                                "2. Confirm its folder is removed from Program Files.\n"
                                "3. Set your preferred PDF reader and web browser as Windows defaults.",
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
                        "Turn off the monitor and unplug the keyboard",
                        "A",
                        "Deleting a desktop icon only removes the shortcut; using Settings -> Apps runs the official uninstaller.",
                    ),
                    (
                        "During a free software installation wizard, why should you choose 'Custom / Advanced' instead of clicking 'Next' blindly?",
                        "To inspect and uncheck optional bundled adware, browser hijackers, or unwanted third-party offers",
                        "Because Express installation deletes Windows Defender",
                        "Because Custom installation makes the CPU run at twice the clock speed",
                        "To bypass User Account Control (UAC) security completely",
                        "A",
                        "Many free installers bundle optional third-party adware that can only be deselected in Custom/Advanced mode.",
                    ),
                ],
            },
            {
                "slug": "windows-malware-defense-digital-mastery-t3",
                "title": "Tier 3: Malware Defense, Cyber Hygiene & Digital Troubleshooting Mastery",
                "tier": "tier_3",
                "hours": 20,
                "summary": (
                    "Recognize, block, and remove malware, ransomware, trojans, and phishing scams using built-in "
                    "Windows Security (Microsoft Defender), browser hardening, USB hygiene, and structured "
                    "troubleshooting—graduating ready for any advanced ICT or industrial trade track."
                ),
                "safety": (
                    "Cyber & Incident Response Safety: Immediately disconnect an infected machine from Wi-Fi/Ethernet "
                    "before running offline malware scans; never pay ransomware demands; never enter passwords or OTPs "
                    "into links received via unsolicited SMS, WhatsApp, or email."
                ),
                "tools": (
                    "Windows 10/11 PC with Microsoft Defender, Web Browser (Edge/Chrome/Firefox), Two-Factor "
                    "Authenticator App, Clean USB Recovery Drive"
                ),
                "modules": [
                    (
                        "Module 1: Malware Awareness, Attack Vectors & Scam Prevention",
                        [
                            (
                                "1.1 Know Your Digital Enemies: Viruses, Trojans, Ransomware, Spyware & Adware",
                                "Understand how each threat behaves: Trojans disguised as cracked software or fake PDF invoices, "
                                "Ransomware encrypting user files, Spyware/Keyloggers stealing passwords, and Browser Hijackers "
                                "flooding pop-ups.",
                                "Trojan Horse, Ransomware, Spyware/Keylogger, Browser Hijacker, Phishing & Credential Harvesting",
                                "1. Classify 5 real-world infection scenarios by malware type and entry vector.\n"
                                "2. Inspect a sample phishing URL to spot look-alike domain typosquatting.\n"
                                "3. Audit browser extensions and remove any unknown add-ons.",
                            ),
                            (
                                "1.2 Everyday Infection Traps: Fake Download Buttons, Cracked Apps, USB Drives & Phishing",
                                "Build unbreakable street-smart habits: spot deceptive 'DOWNLOAD NOW' banner ads, reject pirated "
                                "'activator/crack' tools (the #1 malware source on Windows), scan unknown USB flash drives before "
                                "opening files, and verify sender domains before clicking links.",
                                "Malvertising Fake Buttons, Software Crack Trojans, USB Autorun Hygiene, HTTPS & Domain Verification",
                                "1. Enable Windows Defender 'Scan removable drives' policy.\n"
                                "2. Practice right-clicking a USB drive in File Explorer -> 'Scan with Microsoft Defender'.\n"
                                "3. Turn on Multi-Factor Authentication (2FA) on your primary email account.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Malware Detection, Removal & Troubleshooting Toolkit",
                        [
                            (
                                "2.1 Removing Malware with Microsoft Defender Quick, Full & Offline Scans",
                                "Execute a calm, professional malware cleanup without paying for fake antivirus scams: isolate "
                                "network access if needed, clear browser notifications/extensions, run Microsoft Defender Full Scan "
                                "and Microsoft Defender Offline Scan (which reboots before rootkits load), and quarantine threats.",
                                "Microsoft Defender Antivirus, Quarantine vs. Remove, Defender Offline Scan, Browser Notification Reset",
                                "1. Open Windows Security -> Virus & threat protection -> Scan options.\n"
                                "2. Run a Quick Scan and review Protection History.\n"
                                "3. Clear spam site notification permissions in browser Settings -> Privacy and security.",
                            ),
                            (
                                "2.2 Structured Troubleshooting & Career Pathway Readiness",
                                "Apply the 5-step technician troubleshooting method (Observe -> Check Connections -> Restart/Isolate -> "
                                "Check Task Manager/Settings -> Document Fix) to solve Wi-Fi drops, no-audio issues, frozen apps, "
                                "and full disks—ready to enroll in Workstation/Server Hardware, Solar, or Industrial Automation.",
                                "5-Step Troubleshooting Method, Network Adapter Reset, Audio Output Selection, Standard vs. Admin Account",
                                "1. Diagnose and resolve 3 simulated Windows user issues (no sound, missing file, slow startup).\n"
                                "2. Verify standard user vs. administrator account privileges.\n"
                                "3. Complete the Tier 3 Digital Readiness Capstone Assessment.",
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
                        "Defender Offline runs outside the active Windows kernel so stealthy malware and rootkits cannot hide.",
                    ),
                ],
            },
        ]

        # Seed all 3 tiers + modules + lessons + quizzes
        tier1_course = None
        for idx, spec in enumerate(tiers_spec, start=1):
            course, _ = TradeCourse.objects.update_or_create(
                slug=spec["slug"],
                defaults={
                    "category": cat,
                    "title": spec["title"],
                    "tier": spec["tier"],
                    "estimated_hours": spec["hours"],
                    "summary": spec["summary"],
                    "safety_guidelines": spec["safety"],
                    "required_tools": spec["tools"],
                    "is_active": True,
                },
            )
            if idx == 1:
                tier1_course = course

            for m_order, (mod_title, lessons) in enumerate(spec["modules"], start=1):
                mod, _ = CourseModule.objects.update_or_create(
                    trade_course=course,
                    order=m_order,
                    defaults={
                        "title": mod_title,
                        "description": f"Self-paced mastery module for {course.title}.",
                    },
                )
                for l_order, (l_title, l_summary, l_tools, l_steps) in enumerate(lessons, start=1):
                    TradeLesson.objects.update_or_create(
                        module=mod,
                        order=l_order,
                        defaults={
                            "title": l_title,
                            "technical_summary": l_summary,
                            "tools_required": l_tools,
                            "practical_steps": l_steps,
                            "safety_precautions": spec["safety"],
                            "estimated_minutes": 35,
                        },
                    )

            quiz, _ = Quiz.objects.update_or_create(
                trade_course=course,
                tier=spec["tier"],
                defaults={
                    "title": f"{course.title} — Competency Check",
                    "quiz_type": "summative",
                    "passing_score_percent": 80,
                    "time_limit_minutes": 20,
                    "is_active": True,
                },
            )
            for q_order, (q_text, opt_a, opt_b, opt_c, opt_d, correct, expl) in enumerate(spec["quiz"], start=1):
                QuizQuestion.objects.update_or_create(
                    quiz=quiz,
                    order=q_order,
                    defaults={
                        "question_text": q_text,
                        "option_a": opt_a,
                        "option_b": opt_b,
                        "option_c": opt_c,
                        "option_d": opt_d,
                        "correct_option": correct,
                        "explanation": expl,
                    },
                )

        # Comprehensive 7-Language Glossary (English + French, Spanish, German, Hausa, Igbo, Yoruba)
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

        for term, definition, translations in glossary_entries:
            TradeGlossaryTerm.objects.update_or_create(
                category=cat,
                term=term[:80],
                defaults={
                    "definition": definition,
                    "translations_json": translations,
                },
            )

        # Link to Partner & DFI Roadmap Catalog for Sponsorship & Institutional Discovery
        roadmap_defaults = {
            "category": "Digital Literacy & ICT Readiness",
            "sub_category": "Windows Basic & Computer Husbandry",
            "title": "Windows Basic, Computer Husbandry & Digital Readiness Foundation (Tiers 1–3)",
            "tier_scope": "Tier 1 Free Foundation • Tier 2 Husbandry & Software • Tier 3 Cyber Hygiene QR",
            "summary": (
                "Gateway computer literacy & husbandry pathway designed for first-time learners—covering "
                "inside/outside PC hardware, confident Windows navigation, safe software installation/upgrades, "
                "and Microsoft Defender malware defense prior to entering advanced trade tracks."
            ),
            "target_audience": (
                "First-time PC learners, secondary/tertiary students, civil servants, micro-entrepreneurs, "
                "and incoming vocational trainees needing core Windows fluency."
            ),
            "is_low_data_friendly": True,
            "startup_tool_cost": "low",
            "development_status": "pilot_ready",
            "linked_trade_course": tier1_course,
            "display_order": 5,
            "sponsorship_cta_label": "Sponsor 100-Seat Community Digital Readiness Lab ($6,500)",
        }
        roadmap_obj, _ = RoadmapCourse.objects.update_or_create(
            slug="windows-basic-computer-husbandry-digital-readiness",
            defaults=roadmap_defaults,
        )

        # Seed Sponsored Equipment Slots for Institutional & Community Computer Lab Sponsors
        slots = [
            (
                "Refurbished Business Desktop / Laptop Lab Kit (10 Workstations + UPS)",
                "hardware",
                "Intel Core i5 / 16GB RAM / 256GB NVMe SSD Windows 11 Pro workstations with 650VA surge/UPS units for 100-learner rotating cohorts.",
                "medium",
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
                defaults={
                    "slot_type": s_type,
                    "technical_spec": spec_txt,
                    "cost_tier": cost_t,
                    "estimated_price_display": price_disp[:80],
                    "display_order": ord_num,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                "SUCCESS: Seeded Tier 1-3 Windows Basic, Computer Husbandry & Digital Readiness track (3 tiers, 6 modules, 14 lessons, 7-language glossary, and RoadmapCourse)."
            )
        )