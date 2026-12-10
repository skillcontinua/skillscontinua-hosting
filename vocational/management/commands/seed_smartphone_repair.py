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
    help = "Seeds the 3-Tier Smartphone & Mobile Device Hardware Diagnostics, Micro-Soldering & Board-Level Repair Track."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="smartphone-mobile-hardware-repair",
            defaults=_filter_fields(
                TradeCategory,
                {
                    "name": "Smartphone & Mobile Device Hardware Diagnostics, Micro-Soldering & Board-Level Repair",
                    "description": (
                        "Complete mobile technician career track covering ESD-safe teardown, OLED/LCD screen and lithium "
                        "battery replacement, USB-C sub-board and charging IC diagnostics, DC bench power supply current "
                        "analysis, SMD micro-soldering, and repair shop quality control."
                    ),
                    "icon_class": "bi-phone",
                },
            ),
        )

        tiers_spec = [
            {
                "slug": "smartphone-hardware-repair-t1",
                "title": "Tier 1: ESD-Safe Disassembly, Screen/Battery Replacement & Modular Servicing",
                "tier": "tier_1",
                "hours": 22,
                "description": (
                    "Perform zero-damage smartphone teardowns, display assembly swaps, swollen Li-Po battery extractions, "
                    "and charging sub-board replacements with strict Electrostatic Discharge (ESD) and thermal safety."
                ),
                "safety": (
                    "Lithium-Polymer Fire & ESD Safety: Never pry or puncture swollen Li-Po pouches with metal tools; "
                    "keep a dry fire-safety sand bucket at the bench; wear an ESD wrist strap; and disconnect the battery "
                    "FPC connector before touching any other ribbon cable."
                ),
                "tools": (
                    "ESD Mat & Grounded Wrist Strap, Precision Torx/Pentalobe/Phillips Driver Set, Heating Pad (80°C), "
                    "Nylon Spudgers & Opening Picks, Suction Cup, Isopropyl Alcohol (99% IPA), B-7000 Frame Adhesive"
                ),
                "field_tips": (
                    "Always dry-test a replacement OLED/LCD display by connecting its flex and battery BEFORE applying "
                    "frame adhesive—suppliers void warranties once protective films are peeled or glue is applied."
                ),
                "modules": [
                    (
                        "Module 1: ESD Bench Setup, Safe Entry & Li-Po Battery Isolation",
                        [
                            (
                                "1.1 ESD Protection, Screw Mapping & Controlled Adhesive Heating",
                                "Prepare a static-safe repair bench, organize multi-length screws to prevent long-screw "
                                "board damage, and soften back-glass or screen adhesives safely.",
                                "1. Ground ESD mat and wrist strap, power off device, and eject SIM tray first.\n"
                                "2. Pre-heat back cover or display perimeter to 75°C–85°C for 3 minutes.\n"
                                "3. Slice adhesive with plastic picks (<2mm depth) while avoiding fingerprint/volume flexes.\n"
                                "Trap: Driving a longer screw into a short standoff and severing internal PCB traces.",
                            ),
                            (
                                "1.2 Safe Swollen Battery Removal & Battery-First Disconnect Rule",
                                "Isolate battery power immediately upon opening, release stretch-release adhesive tabs, "
                                "and remove degraded Li-Po packs without bending or puncturing cells.",
                                "1. Pry battery FPC connector straight up using a flat nylon spudger.\n"
                                "2. Drip 99% IPA under stubborn battery adhesive and lift gently with a plastic card.\n"
                                "3. Inspect battery connector pins before seating the replacement pack.\n"
                                "Trap: Unplugging a display flex while the battery is still connected, blowing the backlight filter.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Display Assemblies, Sub-Boards & Pre-Seal Testing",
                        [
                            (
                                "2.1 OLED/LCD Screen Replacement & Frame Bezel Preparation",
                                "Clean shattered glass and old adhesive from mid-frames, transfer earpiece/sensor brackets, "
                                "and seat replacement displays with uniform clamp pressure.",
                                "1. Scrape old frame glue cleanly and wipe bezel with 99% IPA.\n"
                                "2. Dry-fit screen, connect display + battery, and test touch across the entire grid.\n"
                                "3. Apply thin, even bead of B-7000 adhesive and cure under gentle spring clamps for 45 mins.\n"
                                "Trap: Over-clamping OLED panels, creating permanent purple pressure spots.",
                            ),
                            (
                                "2.2 Charging Dock Sub-Boards, Speakers & Coaxial RF Antenna Routing",
                                "Replace damaged USB-C charging daughterboards, loudspeakers, and vibrators while "
                                "protecting delicate U.FL coaxial signal cables.",
                                "1. Unclip U.FL coaxial antenna plugs vertically with curved tweezers.\n"
                                "2. Route RF cables cleanly inside frame channels so they are not pinched by the mid-frame.\n"
                                "3. Verify cellular signal bars, microphone recording, and fast charging after reassembly.\n"
                                "Trap: Pinching a coaxial cable under a screw boss, causing 'No Service' faults.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "Which connector must be disconnected FIRST after opening a smartphone back cover?",
                        "The Battery FPC connector",
                        "The OLED Display flex connector",
                        "The Rear Camera module flex",
                        "The U.FL RF antenna cable",
                        "A",
                        "Disconnecting the battery first eliminates live voltage rails and prevents shorting backlight or PMIC circuits.",
                    ),
                    (
                        "Why must a replacement smartphone screen be tested BEFORE applying frame adhesive?",
                        "To verify display, touch, and brightness while supplier warranty seals are still intact",
                        "Because glue conducts 220V AC power",
                        "Because OLED screens cannot turn on without glue",
                        "To drain the battery completely",
                        "A",
                        "Dry-testing catches defective panels before peeling seals or applying glue, preserving supplier exchange rights.",
                    ),
                ],
            },
            {
                "slug": "smartphone-hardware-repair-t2",
                "title": "Tier 2: Multimeter Diagnostics, DC Power Supply Analysis & Charging Circuits",
                "tier": "tier_2",
                "hours": 26,
                "description": (
                    "Diagnose dead, liquid-damaged, and non-charging smartphones at the circuit level using a True-RMS "
                    "multimeter in Diode Mode, USB power meters, and a regulated DC Bench Power Supply."
                ),
                "safety": (
                    "Bench Power & Ultrasonic Chemical Safety: Limit DC bench power supply to 4.0V–4.2V and 2.0A max "
                    "when injecting voltage; avoid breathing rosin/flux fumes by running a carbon fume extractor; and "
                    "never put unsealed MEMS microphones or cameras into ultrasonic cleaners."
                ),
                "tools": (
                    "Regulated DC Bench Power Supply (30V/5A), True-RMS Digital Multimeter, USB-C Volt/Amp Meter, "
                    "Boot Cable Set, Rosin Pen / Thermal Camera, Stereo Trinocular Microscope"
                ),
                "field_tips": (
                    "In Diode Mode, place the RED probe on ground and probe test pads with the BLACK probe—a reading "
                    "of 0.000V–0.005V on a VBAT or VPH_PWR line confirms a dead short to ground."
                ),
                "modules": [
                    (
                        "Module 1: Diode Mode Measurements & DC Bench Power Supply Boot Signatures",
                        [
                            (
                                "1.1 Diode Mode (Red-to-Ground) Reference Readings & Short Detection",
                                "Measure voltage drop across FPC connectors and power rails in Diode Mode to isolate "
                                "shorted capacitors, open lines, and damaged filters.",
                                "1. Set multimeter to Diode Mode; place Red probe on shield ground, Black probe on target pin.\n"
                                "2. Compare readings against known-good board values (typically 0.300V–0.650V on data/power lines).\n"
                                "3. Flag 0.000V (short to ground) or OL (open circuit / broken trace).\n"
                                "Trap: Measuring resistance/diode values on a powered board with battery attached.",
                            ),
                            (
                                "1.2 Interpreting DC Bench Power Supply Current Draw (0.00A vs. Pre-Boot Short vs. Hang)",
                                "Power the mainboard at 4.0V via a boot cable and diagnose boot stages from milliamps "
                                "before and after pressing the power button.",
                                "1. High current (>1.0A) immediately upon clipping PSU: primary rail (VBAT/VPH_PWR) short.\n"
                                "2. 0.00A after pressing power key: faulty power flex, open power line, or dead PMIC.\n"
                                "3. Stuck at 0.08A–0.15A: CPU, RAM, or UFS/eMMC storage communication fault.\n"
                                "Trap: Setting the DC PSU to 9V or 12V instead of 4.0V and destroying the PMIC.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: USB-C Charging Path, Water-Damage Recovery & Thermal Short Tracing",
                        [
                            (
                                "2.1 Tracing VBUS, CC1/CC2, OVP IC & Charging IC Faults",
                                "Diagnose slow charging, fake charging, and zero-current USB-C ports from the receptacle "
                                "through the Over-Voltage Protection (OVP) IC to the battery terminal.",
                                "1. Check USB-C meter draw (0.00A vs 0.45A fallback vs 1.8A+ fast charge).\n"
                                "2. Verify 5.0V VBUS entering OVP IC and exiting toward the main Charging IC.\n"
                                "3. Inspect CC1/CC2 configuration pins for corrosion or bent contacts.\n"
                                "Trap: Replacing three batteries in a row without checking a shorted OVP or Charging IC.",
                            ),
                            (
                                "2.2 Liquid-Damage Triage & Rosin-Vapor / Thermal Short Pinpointing",
                                "Clean corroded boards safely and locate shorted SMD ceramic capacitors in seconds using "
                                "rosin vapor coating and controlled current injection.",
                                "1. Disconnect battery immediately, remove shields, and scrub corrosion with 99% IPA.\n"
                                "2. Coat suspected shorted rail area with fine white rosin smoke.\n"
                                "3. Inject 1.5V–3.0V (2A limit) onto the shorted rail; the shorted capacitor melts rosin first.\n"
                                "Trap: Injecting 4.2V directly into a 1.1V CPU core rail without checking schematic voltage.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "When connecting a smartphone mainboard to a DC Bench Power Supply at 4.0V, the meter jumps to 1.8A BEFORE pressing the power button. What does this indicate?",
                        "A primary power rail short (VBAT or VPH_PWR shorted to ground)",
                        "A completely healthy phone ready to boot",
                        "A broken screen backlight LED",
                        "A discharged SIM card",
                        "A",
                        "Current draw before pressing the power key means voltage on VBAT/VPH_PWR is leaking straight to ground.",
                    ),
                    (
                        "How are multimeter probes placed when taking Diode Mode reference readings on a smartphone board?",
                        "Red probe on PCB Ground, Black probe on the test pin (with battery disconnected)",
                        "Black probe on Ground, Red probe on pin while battery is charging",
                        "Both probes on the same ground shield",
                        "Across live 220V AC mains",
                        "A",
                        "Red-to-ground reverse-biases internal IC protection diodes so the meter displays clean junction voltage drops.",
                    ),
                ],
            },
            {
                "slug": "smartphone-hardware-repair-t3",
                "title": "Tier 3: Micro-Soldering, SMD Rework, Jumper Repair & Repair Shop Mastery",
                "tier": "tier_3",
                "hours": 28,
                "description": (
                    "Master microscope micro-soldering: replace soldered USB-C ports, FPC connectors, and QFN/BGA ICs, "
                    "rebuild ripped PCB pads with 0.02mm jumper wire, and run a profitable phone repair workshop."
                ),
                "safety": (
                    "Fume Extraction & Burn Prevention: Run an active HEPA/carbon fume extractor during all soldering and "
                    "hot-air rework; shield adjacent plastic connectors and cameras with Kapton tape; and park hot-air "
                    "wands in magnetic auto-sleep cradles."
                ),
                "tools": (
                    "Trinocular Stereo Microscope (7x–45x), T12/C210 Micro-Soldering Station, Digital Hot-Air Rework Station, "
                    "No-Clean Tacky Flux, Leaded 63/37 & Low-Melt 138°C Bismuth Solder, 0.02mm Insulated Jumper Wire, UV Solder Mask"
                ),
                "field_tips": (
                    "Blending 138°C low-melt bismuth solder onto multi-pin USB-C ports before applying hot air lowers "
                    "reflow temperature dramatically—preventing melted microphones and ripped PCB pads."
                ),
                "modules": [
                    (
                        "Module 1: Thermal Control, USB-C Port Soldering & IC Rework",
                        [
                            (
                                "1.1 Soldering Iron & Hot-Air Thermal Profiles with Kapton Shielding",
                                "Dial in airflow and nozzle temperature for 0201 passives, FPC sockets, and shielded "
                                "ICs without popcorning nearby underfilled chips.",
                                "1. Shield neighboring plastic FPCs and MEMS mics with 2 layers of Kapton tape.\n"
                                "2. Apply tacky flux and set hot air to 350°C–370°C at 40%–50% airflow.\n"
                                "3. Wait until solder turns mirror-liquid before lifting component with zero upward force.\n"
                                "Trap: Lifting an IC before all pins have reflowed, tearing copper pads off the fiberglass.",
                            ),
                            (
                                "1.2 Board-Mounted USB-C Receptacle Replacement Using Low-Melt Alloy",
                                "Remove damaged soldered USB-C ports cleanly, wick anchor holes, and solder dual-row "
                                "pins without solder bridges.",
                                "1. Flow 138°C bismuth solder into the 4 anchor legs and rear pins.\n"
                                "2. Lift port gently with hot air, then clean holes with fluxed solder wick.\n"
                                "3. Seat new USB-C port, tack anchor legs, and drag-solder rear pins under the microscope.\n"
                                "Trap: Leaving a solder bridge between VBUS (5V) and CC1/D+ pins, frying the USB controller.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Micro-Jumper Trace Reconstruction & Repair Workshop Operations",
                        [
                            (
                                "2.1 Rebuilding Ripped Pads with 0.02mm Jumper Wire & UV Solder Mask",
                                "Expose broken copper vias with a surgical blade, coil micro-jumpers, and cure green UV "
                                "solder mask for factory-grade mechanical strength.",
                                "1. Scrape 0.5mm of green mask off the surviving trace to reveal bright copper.\n"
                                "2. Tin trace and solder 0.02mm enameled copper jumper wire into a tiny pad coil.\n"
                                "3. Coat with UV solder mask and cure under UV LED lamp for 30 seconds.\n"
                                "Trap: Leaving uninsulated jumper wire exposed where a metal shield can short it.",
                            ),
                            (
                                "2.2 10-Point Repair Shop Quality Control, Intake Waiver & Parts Inventory",
                                "Run a standardized intake/output checklist, price board-level repairs profitably, and "
                                "maintain fast-moving screen/battery/port stock.",
                                "1. Log device IMEI, cosmetic condition, and pre-repair faults on customer intake ticket.\n"
                                "2. Run 10-point post-repair QC (display, touch, cameras, mic, speaker, SIM, Wi-Fi, charge).\n"
                                "3. Price micro-soldering by diagnostic complexity + warranty coverage, not parts cost alone.\n"
                                "Trap: Returning a repaired phone with a disconnected earpiece or unseated proximity sensor.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "Why do technicians blend 138°C low-melt bismuth solder onto a damaged USB-C port before removing it?",
                        "It lowers the alloy melting point so the port lifts cleanly at lower heat without tearing PCB pads or damaging nearby mics",
                        "It makes the USB-C port waterproof",
                        "It increases battery voltage to 24V",
                        "It replaces the need for flux",
                        "A",
                        "Low-melt bismuth reduces thermal stress on the sub-board and prevents lifted traces during desoldering.",
                    ),
                    (
                        "What is the #1 cause of ripped copper pads during hot-air SMD rework?",
                        "Pulling or nudging the component with tweezers before every solder joint is completely molten",
                        "Using too much Kapton tape",
                        "Cleaning flux with 99% isopropyl alcohol",
                        "Using a stereo microscope",
                        "A",
                        "Until solder reaches full liquidus, solid joints hold the copper foil tightly; pulling rips the pad off the PCB.",
                    ),
                ],
            },
        ]

        lesson_media = {
            ("tier_1", "1.1"): ("vocational/diagrams/mobile/t1_teardown_esd.svg", "Figure 1.1: ESD Bench Setup, Screw Mapping & Adhesive Heating", ""),
            ("tier_1", "1.2"): ("vocational/diagrams/mobile/t1_teardown_esd.svg", "Figure 1.2: Battery-First Disconnect & Safe Li-Po Removal", ""),
            ("tier_1", "2.1"): ("vocational/diagrams/mobile/t1_teardown_esd.svg", "Figure 2.1: OLED/LCD Dry-Test & Frame Bonding Workflow", ""),
            ("tier_1", "2.2"): ("vocational/diagrams/mobile/t1_teardown_esd.svg", "Figure 2.2: Sub-Board & Coaxial RF Antenna Routing", ""),
            ("tier_2", "1.1"): ("vocational/diagrams/mobile/t2_dc_psu_charging.svg", "Figure T2-1.1: Diode Mode (Red-to-Ground) Reference Diagnostics", ""),
            ("tier_2", "1.2"): ("vocational/diagrams/mobile/t2_dc_psu_charging.svg", "Figure T2-1.2: DC Bench Power Supply Current Boot Signatures", ""),
            ("tier_2", "2.1"): ("vocational/diagrams/mobile/t2_dc_psu_charging.svg", "Figure T2-2.1: USB-C VBUS, OVP IC & Charging Path Analysis", ""),
            ("tier_2", "2.2"): ("vocational/diagrams/mobile/t2_dc_psu_charging.svg", "Figure T2-2.2: Liquid-Damage Triage & Rosin Short Tracing", ""),
            ("tier_3", "1.1"): ("vocational/diagrams/mobile/t3_microsoldering_qc.svg", "Figure T3-1.1: Hot-Air Thermal Profiles & Kapton Shielding", ""),
            ("tier_3", "1.2"): ("vocational/diagrams/mobile/t3_microsoldering_qc.svg", "Figure T3-1.2: Low-Melt Bismuth USB-C Port Rework", ""),
            ("tier_3", "2.1"): ("vocational/diagrams/mobile/t3_microsoldering_qc.svg", "Figure T3-2.1: 0.02mm Micro-Jumper Trace & UV Mask Repair", ""),
            ("tier_3", "2.2"): ("vocational/diagrams/mobile/t3_microsoldering_qc.svg", "Figure T3-2.2: 10-Point Repair Shop QC & Service Pricing", ""),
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
                            "summary": f"Applied mobile hardware repair and micro-soldering module for {course.title}.",
                        },
                    ),
                )
                for l_order, (l_title, l_obj, l_steps) in enumerate(lessons, start=1):
                    code_prefix = l_title.split(" ", 1)[0]
                    v_path, v_cap, v_url = lesson_media.get(
                        (spec["tier"], code_prefix),
                        ("vocational/diagrams/mobile/t1_teardown_esd.svg", f"Visual Guide: {l_title}", ""),
                    )
                    TradeLesson.objects.update_or_create(
                        module=mod,
                        order=l_order,
                        defaults=_filter_fields(
                            TradeLesson,
                            {
                                "title": l_title,
                                "estimated_minutes": 40,
                                "learning_objectives": l_obj,
                                "practical_walkthrough": l_steps,
                                "practice_activity": l_steps,
                                "diagram_or_visual_guide": (
                                    f"[{v_cap}]\n"
                                    f"Review the board-level diagnostic diagram below and practice fault isolation in the Mobile Diagnostics Bench."
                                ),
                                "visual_asset_path": v_path,
                                "visual_caption": v_cap,
                                "video_url": v_url,
                                "safety_and_traps": f"{spec['safety']}\n{l_steps}",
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
                        "time_limit_minutes": 25,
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
                "Electrostatic Discharge (ESD)",
                "Sudden flow of static electricity between charged objects that can silently destroy CMOS and PMIC microchips on smartphone boards.",
                {
                    "fr": ("Décharge électrostatique (ESD)", "Flux soudain d'électricité statique pouvant endommager les puces électroniques d'un smartphone."),
                    "es": ("Descarga electrostática (ESD)", "Flujo repentino de electricidad estática que puede dañar circuitos integrados sensibles."),
                    "de": ("Elektrostatische Entladung (ESD)", "Plötzlicher statischer Stromfluss, der empfindliche Smartphone-Chips zerstören kann."),
                    "ha": ("Wutar Tsaye (ESD)", "Wutar jiki mai ƙarfi da ke iya lalata ƙananan kwakwalwar waya (IC) idan ba a sa safar hannu ta ESD ba."),
                    "ig": ("Ọkụ Static (ESD)", "Ọkụ static nke nwere ike imebi obere ibe kọmputa dị n'ime ekwentị."),
                    "yo": ("Ìtújáde Iná Static (ESD)", "Iná static tí ó lè ba àwọn ẹ̀yà inú fóònù jẹ́ nígbà tí a bá ń tún un ṣe."),
                },
            ),
            (
                "Diode Mode (Red-to-Ground)",
                "Multimeter test method placing the red probe on PCB ground and black probe on a circuit pin to read semiconductor voltage drops and detect shorts.",
                {
                    "fr": ("Mode diode (rouge à la masse)", "Méthode de mesure au multimètre (sonde rouge à la masse) pour détecter courts-circuits et coupures."),
                    "es": ("Modo diodo (rojo a tierra)", "Prueba con multímetro (punta roja a tierra) para medir caídas de voltaje y detectar cortos."),
                    "de": ("Diodenmodus (Rot an Masse)", "Multimeter-Messung mit roter Prüfspitze an Masse zur Erkennung von Kurzschlüssen."),
                    "ha": ("Gwajin Diode Mode (Ja a Ƙasa)", "Hanyar gwajin multimeter ta sanya jan waya a ground don gano gajeriyar da'ira (short)."),
                    "ig": ("Nnwale Diode Mode (Uhie n'Ala)", "Ụzọ e si eji multimeter achọpụta ebe ọkụ jikọtara n'ụzọ na-ezighi ezi (short)."),
                    "yo": ("Àyẹ̀wò Diode Mode (Pupa sí Ilẹ̀)", "Ọ̀nà lílo multimeter láti mọ ibi tí iná ti jóná tàbí ṣe short lórí bọ́ọ̀dù."),
                },
            ),
            (
                "VPH_PWR / VBAT Primary Rail",
                "Main battery power distribution rail supplying voltage across the smartphone motherboard before the power button is pressed.",
                {
                    "fr": ("Rail primaire VPH_PWR / VBAT", "Ligne principale d'alimentation batterie distribuant la tension sur la carte mère avant démarrage."),
                    "es": ("Línea principal VPH_PWR / VBAT", "Bus primario de alimentación de batería que energiza la placa base antes del encendido."),
                    "de": ("Primärschiene VPH_PWR / VBAT", "Haupt-Batterieversorgungsleitung auf der Smartphone-Hauptplatine vor dem Einschalten."),
                    "ha": ("Babbar Layin Wuta (VPH_PWR / VBAT)", "Babban layin da ke rarraba wutar baturi zuwa dukkan sassan allon waya."),
                    "ig": ("Ụzọ Ike Isi (VPH_PWR / VBAT)", "Isi eriri na-ekesa ike batrị n'ime bọọdụ ekwentị tupu agbanye ya."),
                    "yo": ("Ọ̀nà Agbára Àkọ́kọ́ (VPH_PWR / VBAT)", "Ọ̀nà pàtàkì tí ń pín agbára bátìrì káàkiri inú bọ́ọ̀dù fóònù."),
                },
            ),
            (
                "Low-Melt Bismuth Solder (138°C)",
                "Specialty alloy mixed into factory lead-free joints to lower melting temperature, enabling safe removal of USB-C ports and shields without lifting PCB pads.",
                {
                    "fr": ("Soudure basse fusion bismuth (138 °C)", "Alliage abaissant la température de fusion pour dessouder ports USB-C et blindages sans arracher les pistes."),
                    "es": ("Soldadura de baja fusión (138 °C)", "Aleación de bismuto que reduce el punto de fusión para retirar puertos USB-C sin dañar pistas."),
                    "de": ("Niedrigschmelzendes Wismutlot (138 °C)", "Speziallot zum schonenden Auslöten von USB-C-Buchsen ohne Beschädigung der Leiterbahnen."),
                    "ha": ("Sinadarin Solder Mai Sanyin Narke (138°C)", "Sinadarin da ke rage zafin narkewa don cire bakin caji ba tare da lalata allon waya ba."),
                    "ig": ("Solder Na-agbaze Ngwa Ngwa (138°C)", "Ihe solder na-enyere aka wepụ ọdụ chajị USB-C n'ebipụghị eriri bọọdụ."),
                    "yo": ("Solder Oníwọ̀n Ooru Kékeré (138°C)", "Solder tí ń mú kí yíyọ ẹnu agbára USB-C rọrùn láì fa àwọn ojú irin bọ́ọ̀dù ya."),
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
                        "glossary_category": "tools",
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
                "category": "Electronics & Micro-Repair Trades",
                "sub_category": "Mobile Device & Board-Level Repair",
                "title": "Smartphone & Mobile Device Hardware Diagnostics, Micro-Soldering & Board-Level Repair (Tiers 1–3)",
                "tier_scope": "Tier 1 Teardown & OLED/Batt • Tier 2 DC PSU & Charging • Tier 3 Micro-Soldering",
                "summary": (
                    "Self-employment technical repair pathway taking learners from ESD-safe screen and battery swaps "
                    "to DC bench power supply current diagnostics, Diode Mode short finding, low-melt USB-C rework, "
                    "and 0.02mm micro-jumper PCB restoration."
                ),
                "target_audience": (
                    "Youth apprentices, phone accessories vendors, electronics hobbyists, and aspiring micro-soldering "
                    "repair workshop owners."
                ),
                "is_low_data_friendly": True,
                "startup_tool_cost": "low",
                "development_status": "pilot_ready",
                "linked_trade_course": tier1_course,
                "display_order": 8,
                "sponsorship_cta_label": "Sponsor 20-Bench Mobile Micro-Soldering & Repair Hub ($7,200)",
            },
        )
        roadmap_obj, _ = RoadmapCourse.objects.update_or_create(
            slug="smartphone-mobile-hardware-diagnostics-microsoldering",
            defaults=roadmap_defaults,
        )

        slots = [
            (
                "Trinocular Microscope, Hot-Air Rework & T12 Micro-Soldering Station (10 Benches)",
                "hardware",
                "7x–45x stereo microscopes with LED ring lights, digital hot-air rework stations, T12 irons, and fume extractors.",
                "medium",
                "$4,300 (₦6,880,000)",
                1,
            ),
            (
                "DC Bench Power Supply, True-RMS Multimeter & Precision Teardown Kits (20 Sets)",
                "tool",
                "30V/5A regulated DC PSUs with boot cables, True-RMS multimeters, ESD mats, heating pads, and precision driver sets.",
                "low",
                "$1,850 (₦2,960,000)",
                2,
            ),
            (
                "100-Trainee Practice Dead-Board Pack & QR Technician Credential Vouchers",
                "software",
                "Scrap practice motherboards, 0.02mm jumper wire, low-melt solder, UV masks, and QR-verifiable repair certificates.",
                "low",
                "$1,050 (₦1,680,000)",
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
                "SUCCESS: Seeded Tier 1-3 Smartphone & Mobile Device Hardware Diagnostics, Micro-Soldering & Board-Level Repair track (3 tiers, 6 modules, 12 lessons, 7-language glossary, and RoadmapCourse)."
            )
        )
