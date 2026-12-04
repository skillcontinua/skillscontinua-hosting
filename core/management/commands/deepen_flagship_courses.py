from django.core.management.base import BaseCommand
from django.db import transaction

from vocational.models import TradeCourse, TradeModule, TradeLesson, TradeGlossaryTerm
from assessments.models import Quiz, Question


FLAGSHIP_SPECS = [
    {
        "match": ["cybersecurity", "network defense"],
        "tools": "Nmap 7.9x, Wireshark, Burp Suite Community, OpenSSL, Linux CLI (Ubuntu/Kali), UFW/iptables, KeePassXC/MFA",
        "safety": "Written Rules of Engagement (RoE) required before any active scan. Detonate unknown payloads strictly inside air-gapped VMs.",
        "diagram": "[External WAN / Threat Actor] ---> [Edge Firewall / IDS] ---> [DMZ / Reverse Proxy] ---> [VLAN Segmented LAN] ---> [SIEM Log Collector]",
        "ref_table": (
            "Protocol / Port | Service | Common Attack Vector | Hardening Standard\n"
            "TCP 22 | SSH | Credential brute-force | Key-only auth, PermitRootLogin no, Fail2Ban\n"
            "TCP 443 | HTTPS / TLS | Downgrade / weak cipher | TLS 1.3 only, HSTS, OCSP stapling\n"
            "UDP 53 | DNS | Cache poisoning / tunneling | DNSSEC, encrypted DoH/DoT upstream\n"
            "TCP 3389 | RDP | Exposed lateral movement | Block WAN 3389; enforce VPN + MFA"
        ),
        "scenario": (
            "SOC Triage Case: Outbound DNS queries spike 400% from a finance workstation at 02:15 UTC toward high-entropy subdomains. "
            "You isolate the host VLAN, capture PCAP traffic in Wireshark, identify base64-encoded DNS tunneling, revoke compromised session tokens, and deploy egress DNS filtering."
        ),
        "glossary": [
            ("CIA Triad", "Confidentiality, Integrity, and Availability", "Core security model governing access control, tamper detection, and uptime resilience."),
            ("Least Privilege", "Principle of Least Privilege (PoLP)", "Restricting user and service accounts to the minimum permissions required for their exact task."),
            ("SIEM", "Security Information and Event Management", "Centralized log aggregation and correlation engine that detects multi-stage intrusion patterns."),
            ("Zero Trust", "Zero Trust Network Architecture (ZTNA)", "Continuous identity, device posture, and micro-segmented verification regardless of network location."),
        ],
        "questions": [
            ("Which Nmap flag performs a TCP SYN stealth scan while probing service versions?",
             "nmap -sS -sV <target>", "nmap -sn -PE <target>", "nmap -sU -p 80 <target>", "nmap -oN scan.txt", "A",
             "-sS initiates half-open TCP SYN probes and -sV fingerprints listening service banners."),
            ("During incident containment on a suspected ransomware host, what is the FIRST safe action?",
             "Power off the PSU immediately", "Isolate network/VLAN connectivity while preserving volatile RAM", "Delete suspicious binaries in Temp", "Reboot into Safe Mode", "B",
             "Network isolation stops lateral spread while keeping volatile memory intact for forensic triage."),
        ],
    },
    {
        "match": ["drone", "uav"],
        "tools": "Temperature-Controlled Soldering Iron (380°C), Digital Multimeter, LiPo Balance Charger & Fireproof Safe Bag, Betaflight / Mission Planner, Prop Balancer, Smoke Stopper",
        "safety": "REMOVE ALL PROPELLERS before connecting USB or LiPo power on the bench. Never discharge LiPo cells below 3.30V/cell or charge unattended.",
        "diagram": "[4S/6S LiPo Pack] ---> [XT60 + Smoke Stopper] ---> [PDB / 4-in-1 ESC] ---> [Flight Controller (STM32 + IMU)] ---> [Brushless Motors + ELRS RX + GPS]",
        "ref_table": (
            "LiPo Cell State | Voltage per Cell | 4S Pack Total | Operational Action\n"
            "Full Charge | 4.20 V | 16.80 V | Ready for flight; do not store >48h at full charge\n"
            "Storage Voltage | 3.80 – 3.85 V | 15.20 – 15.40 V | Mandatory for storage >2 days\n"
            "Low-Battery Land | 3.50 V | 14.00 V | Trigger Return-to-Home (RTH) immediately\n"
            "Critical Cutoff | 3.30 V | 13.20 V | Permanent chemical degradation below this threshold"
        ),
        "scenario": (
            "Field Calibration Case: A survey quadcopter yaws aggressively and oscillates on pitch after a motor swap. "
            "Using Betaflight Blackbox logs and a smoke stopper, you identify a reversed motor spin direction on Motor #3 and loose FC soft-mounting grommets—correcting motor order and filtering eliminates vibration."
        ),
        "glossary": [
            ("ESC", "Electronic Speed Controller", "Three-phase inverter circuit converting DC battery power into timed AC pulses for brushless motors."),
            ("IMU", "Inertial Measurement Unit", "MEMS gyroscope and accelerometer sensor feeding angular rate data to the flight controller PID loop."),
            ("PID Loop", "Proportional-Integral-Derivative Controller", "Closed-loop stabilization algorithm balancing responsiveness against motor heat and oscillation."),
            ("ELRS", "ExpressLRS Control Link", "Low-latency, long-range 2.4GHz/915MHz LoRa radio link between pilot transmitter and UAV receiver."),
        ],
        "questions": [
            ("What is the safe per-cell storage voltage for a LiPo UAV battery pack?",
             "4.20 V per cell", "3.80 V to 3.85 V per cell", "3.20 V per cell", "4.35 V per cell", "B",
             "Storing LiPo packs at 3.80–3.85V/cell prevents internal gas buildup and capacity loss."),
            ("Which safety device should be connected inline between a LiPo pack and a newly soldered quadcopter on first power-up?",
             "A 30A automotive fuse", "A current-limiting Smoke Stopper", "A step-up boost converter", "A 1000uF electrolytic capacitor", "B",
             "A smoke stopper trips within milliseconds if a solder bridge creates a short circuit."),
        ],
    },
    {
        "match": ["automotive", "obd"],
        "tools": "Bidirectional OBD-II Scanner, True-RMS Digital Multimeter, 12V Test Light, Fuel Pressure Gauge, Torque Wrench (10–210 Nm), Hydraulic Jack & 3-Ton Axle Stands",
        "safety": "Never crawl under a vehicle supported solely by a hydraulic jack—lock rated axle stands on solid level ground. Disconnect negative battery terminal before airbag/starter work.",
        "diagram": "[Crank/Cam/O2/MAF Sensors] ---> [5V Reference & Signal Lines] ---> [ECU / PCM Processor] ---> [Fuel Injectors / Ignition Coils / CAN-Bus] ---> [OBD-II DLC Pin 6/14]",
        "ref_table": (
            "OBD-II DTC | System Fault | Key Live PID Check | Primary Root Causes\n"
            "P0171 | System Too Lean (Bank 1) | LTFT > +15%, MAF g/s low | Vacuum leak, dirty MAF, weak fuel pump\n"
            "P0300 | Random/Multiple Misfire | Misfire counters + fuel trim | Worn spark plugs, ignition coil, low compression\n"
            "P0420 | Catalyst Efficiency Below Threshold | Upstream vs Downstream O2 | Degraded catalytic converter or exhaust leak\n"
            "U0100 | Lost Comm with ECM/PCM | CAN-H (2.6V) / CAN-L (2.4V) | Blown ECU fuse, corroded ground, broken CAN wire"
        ),
        "scenario": (
            "Bay Diagnostic Case: A customer arrives with a rough idle and code P0171 after another shop replaced two O2 sensors unnecessarily. "
            "Checking Short-Term and Long-Term Fuel Trims at idle (+24%) versus 2,500 RPM (+4%) proves an unmetered vacuum leak—a smoke test pinpoints a split intake boot in 6 minutes."
        ),
        "glossary": [
            ("LTFT", "Long-Term Fuel Trim", "Stored ECU adaptive fuel correction percentage; values beyond ±10% indicate persistent air/fuel imbalance."),
            ("CAN-Bus", "Controller Area Network (ISO 11898)", "Differential two-wire (CAN-High ~2.6V, CAN-Low ~2.4V, 60Ω termination) automotive data bus."),
            ("DTC", "Diagnostic Trouble Code", "Standardized 5-character fault code (P-Powertrain, B-Body, C-Chassis, U-Network) logged by vehicle modules."),
            ("Parasitic Draw", "Key-Off Battery Current Drain", "Excessive sleep-mode current (>50 mA) caused by a stuck relay or wake-locked control module."),
        ],
        "questions": [
            ("What total resistance should a healthy CAN-Bus network measure across OBD-II Pins 6 and 14 with the battery disconnected?",
             "0 Ohms", "60 Ohms (two 120-Ohm terminating resistors in parallel)", "1,200 Ohms", "10,000 Ohms", "B",
             "Two 120Ω terminating resistors wired in parallel produce an exact 60Ω reading across CAN-H and CAN-L."),
            ("If Long-Term Fuel Trim drops from +23% at idle down to +3% at 2,500 RPM, what is the most likely cause of P0171?",
             "Clogged fuel injectors", "Unmetered vacuum leak downstream of the MAF sensor", "Failed catalytic converter", "High fuel rail pressure", "B",
             "Vacuum leaks affect idle airflow proportionally far more than high-RPM throttle openings."),
        ],
    },
    {
        "match": ["cctv", "surveillance", "intercom"],
        "tools": "RJ45 Pass-Through Crimper, PoE/LAN Cable Verifier, True-RMS Multimeter, Rotary Hammer Drill, Waterproof IP66 Junction Boxes, BNC/DC Compression Tool",
        "safety": "Verify walls with a stud/AC live-wire detector before drilling. Isolate mains AC before wiring 12V DC power supply boxes and change default NVR passwords immediately.",
        "diagram": "[IP PoE Cameras (802.3af/at)] ---> [Cat6 Pure Copper (<90m)] ---> [Managed PoE Switch] ---> [NVR + Surveillance HDD] ---> [Router / Encrypted P2P App]",
        "ref_table": (
            "Standard / Spec | Parameter | Limit / Value | Field Consequence if Exceeded\n"
            "IEEE 802.3af (PoE) | Max Power per Port | 15.4 W (12.95 W at PD) | IR night-vision reboot loop on PTZ/high-IR cams\n"
            "IEEE 802.3at (PoE+) | Max Power per Port | 30.0 W (25.5 W at PD) | Required for motorized varifocal & heated domes\n"
            "Cat6 Ethernet Run | Max Cable Length | 90 m permanent link | Packet loss, link drop to 10Mbps, video freeze\n"
            "12V DC Analog Run | Voltage Drop Limit | >= 11.2 V at camera | Night IR fails to trigger; washed-out monochrome"
        ),
        "scenario": (
            "Commercial Site Case: Four outdoor IR bullet cameras drop offline every night at 19:00 when darkness falls. "
            "Testing at the camera end reveals CCA (copper-clad aluminum) cable dropping PoE voltage under IR LED load—replacing the run with pure bare-copper Cat6 restores 24/7 stability."
        ),
        "glossary": [
            ("PoE", "Power over Ethernet (IEEE 802.3af/at)", "Delivers 48V–54V DC power and Gigabit data simultaneously over twisted-pair Cat6 cabling."),
            ("ONVIF", "Open Network Video Interface Forum", "Interoperability standard allowing IP cameras and NVRs from different vendors to stream reliably."),
            ("T568B", "TIA/EIA-568-B Pinout Standard", "Standard RJ45 wire order: WO, O, WG, Bl, WBl, G, WBr, Br."),
            ("H.265+", "High Efficiency Video Coding", "Smart codec reducing NVR hard-drive storage requirements by up to 50% compared to H.264."),
        ],
        "questions": [
            ("Why do budget CCA (Copper-Clad Aluminum) Cat6 cables frequently cause IP cameras to reboot at night?",
             "CCA blocks IPv4 multicast packets", "Higher DC resistance causes excessive voltage drop when IR night-vision LEDs turn on", "CCA cannot carry T568B signals", "NVRs reject aluminum MAC addresses", "B",
             "When IR illuminators engage at dusk, current spikes and high-resistance CCA cable drops voltage below camera brownout limits."),
            ("What is the maximum recommended permanent link distance for a standard Cat6 PoE camera run without a PoE extender?",
             "30 meters", "50 meters", "90 meters (100 meters total channel)", "250 meters", "C",
             "TIA/EIA standards specify 90m solid horizontal cable plus 10m patch cords before signal attenuation degrades link reliability."),
        ],
    },
    {
        "match": ["solar", "inverter"],
        "tools": "DC/AC True-RMS Clamp Meter, 1000V DC Multimeter, MC4 Crimping & Spanner Set, Hydrometer / Battery Internal Resistance Tester, Insulated Torque Screwdrivers",
        "safety": "PV arrays generate lethal live DC voltage whenever exposed to daylight—cover panels or open the DC isolator before touching MC4 connectors. Never short battery busbars.",
        "diagram": "[PV Array (Series/Parallel)] ---> [DC SPD + DC Breaker] ---> [MPPT Charge Controller] ---> [Battery Bank + Class-T Fuse] ---> [Pure Sine Inverter ---> AC DB]",
        "ref_table": (
            "System Parameter | Formula / Rule | Example (3.5kVA / 24V) | Engineering Margin\n"
            "Daily Energy (Wh) | Sum(Watts x Hours) | 4,800 Wh/day | Add 20% inverter & wiring loss buffer\n"
            "MPPT Voc Limit | Sum(Panel Voc) x 1.15 | Must stay < Inverter Max Voc | Cold-morning Voc spike protection\n"
            "Lithium DoD | Usable Capacity = Ah x V x 0.80 | 200Ah x 25.6V x 0.80 = 4,096 Wh | Preserves 4,000+ cycle life\n"
            "Battery Fuse | 1.25 x Max Continuous Current | 3500W / 24V x 1.25 = ~180A | Class-T or MCCB DC rated"
        ),
        "scenario": (
            "Installation Audit Case: A newly installed 5kVA hybrid inverter shuts down with 'PV Over-Voltage' every crisp morning at 07:30. "
            "Checking string wiring reveals 10 panels wired in series (Voc = 495V) on a 450V MPPT input—reconfiguring into two parallel strings of 5 panels (Voc = 247.5V) permanently solves the fault."
        ),
        "glossary": [
            ("MPPT", "Maximum Power Point Tracking", "DC-DC converter algorithm continuously matching panel impedance to extract peak wattage."),
            ("Voc", "Open-Circuit Voltage", "Maximum voltage a solar panel produces with zero load; increases in cold ambient temperatures."),
            ("DoD", "Depth of Discharge", "Percentage of total battery capacity discharged relative to full capacity (50% tubular vs 80% LiFePO4)."),
            ("SPD", "Surge Protective Device", "Clamping protection diverting lightning-induced DC/AC transients safely to earth ground."),
        ],
        "questions": [
            ("Why must solar string Open-Circuit Voltage (Voc) include a 15% safety margin below the inverter MPPT maximum rating?",
             "Panels produce higher voltage in cold morning temperatures", "Batteries push voltage back into the panels", "MPPT controllers double input voltage at noon", "AC grid frequency raises DC Voc", "A",
             "Solar cell voltage has a negative temperature coefficient—cool, bright mornings push Voc significantly above STC ratings."),
            ("What happens to voltage and current when two identical 400W / 40V / 10A solar panels are wired in SERIES?",
             "40V and 20A", "80V and 10A", "80V and 20A", "20V and 10A", "B",
             "Series wiring sums voltage (40V + 40V = 80V) while string current remains equal to a single panel (10A)."),
        ],
    },
    {
        "match": ["smartphone", "laptop", "computer basics"],
        "tools": "ESD Mat & Wrist Strap, Temperature-Controlled Hot-Air Rework Station, USB-C Power Z Meter, Digital Multimeter, Precision Torx/Pentalobe Drivers, Thermal Paste/Pads",
        "safety": "Disconnect the internal battery flex cable FIRST before removing display/camera connectors or probing motherboard rails. Never puncture swollen lithium-ion pouch cells.",
        "diagram": "[USB-C / DC Jack] ---> [OVP / Charging IC] ---> [Primary System Rail (VPH_PWR / B+)] ---> [PMIC Buck Converters] ---> [CPU / RAM / NAND / Backlight]",
        "ref_table": (
            "Diagnostic State | USB-C / Bench PSU Reading | Fault Domain | First Diagnostic Action\n"
            "0.00 A Draw | No negotiation / dead input | Port, fuse, OVP IC, or DC-in MOSFET | Inspect port pins & measure VBUS at board\n"
            "0.05 – 0.12 A Stuck | Pre-boot rail / PMIC hang | Shorted secondary buck rail or corrupt BIOS/NAND | Check resistance to ground on PMIC coils\n"
            "Instant Max Current | Direct primary rail short | Shorted filter capacitor on VPH_PWR / B+ | Inject 1V/2A & locate hotspot with thermal/alcohol\n"
            "Normal Boot, Black LCD | Backlight / display rail fault | Blown backlight fuse/diode or damaged flex | Shine flashlight at screen to verify image"
        ),
        "scenario": (
            "Bench Repair Case: A laptop powers on with keyboard backlight lit, but the internal display remains black. "
            "Connecting an external HDMI monitor produces a crisp desktop immediately—narrowing the fault to the eDP cable/backlight fuse rather than the GPU or motherboard."
        ),
        "glossary": [
            ("ESD", "Electrostatic Discharge", "High-voltage static pulse capable of silently destroying CMOS logic gates on ungrounded boards."),
            ("PMIC", "Power Management Integrated Circuit", "Multi-channel buck/LDO regulator chip generating core voltages for CPU, RAM, and peripherals."),
            ("Diode Mode", "Multimeter Reverse-Bias Drop Test", "Measuring voltage drop (typically 0.300V–0.650V) across intact semiconductor junctions with power off."),
            ("Thermal Throttling", "Heat-Triggered Clock Reduction", "Automatic CPU/GPU frequency drop caused by dried thermal paste or dust-clogged heatsink fins."),
        ],
        "questions": [
            ("Before disconnecting any internal flex cable on a smartphone or laptop motherboard, which connector must ALWAYS be unplugged first?",
             "The display eDP/MIPI flex", "The internal battery connector", "The Wi-Fi antenna coaxial lead", "The speaker flex cable", "B",
             "Unplugging the battery first prevents live voltage spikes from shorting backlight or CPU lines during disassembly."),
            ("A laptop turns on with fan spin and caps-lock response, and outputs video cleanly over HDMI, but the built-in screen stays dark. What is confirmed?",
             "The CPU and GPU are dead", "The motherboard core is functional; the fault is isolated to the internal display/backlight path", "The RAM modules have failed", "The SSD boot sector is corrupted", "B",
             "Clean external HDMI output proves CPU, GPU, RAM, and POST are healthy, isolating the issue to the panel, eDP cable, or backlight circuit."),
        ],
    },
]


class Command(BaseCommand):
    help = "Deepens flagship technical courses with authentic domain specs, fault tables, and automated MCQ assessments."

    def handle(self, *args, **options):
        updated_courses = 0
        created_quizzes = 0

        for course in TradeCourse.objects.select_related("category").all():
            title_low = course.title.lower()
            spec = None
            for item in FLAGSHIP_SPECS:
                if any(kw in title_low for kw in item["match"]):
                    spec = item
                    break
            if not spec:
                continue

            with transaction.atomic():
                course.required_tools = spec["tools"]
                course.safety_guidelines = spec["safety"]
                course.save(update_fields=["required_tools", "safety_guidelines"])

                # Enrich lessons with domain-specific reference table, diagram, and real-life fault scenario
                lessons = list(TradeLesson.objects.filter(module__trade_course=course).order_by("module__order", "order"))
                for idx, les in enumerate(lessons):
                    les.reference_table = spec["ref_table"]
                    les.diagram_or_visual_guide = spec["diagram"]
                    les.safety_and_traps = (
                        f"CRITICAL SAFETY PROTOCOL:\n{spec['safety']}\n\n"
                        f"Field Diagnostic Trap: Never swap modules blindly before measuring baseline tolerances in the Reference Table above."
                    )
                    if idx % 3 == 2:
                        les.real_life_scenario = spec["scenario"]
                    les.save(update_fields=["reference_table", "diagram_or_visual_guide", "safety_and_traps", "real_life_scenario"])

                # Add authentic domain glossary terms (deduplicating if earlier seeders created duplicates)
                for g_idx, (term, expansion, definition) in enumerate(spec["glossary"], start=1):
                    qs = TradeGlossaryTerm.objects.filter(course=course, term=term).order_by("id")
                    defaults = {
                        "category": course.category,
                        "topic_group": "Flagship Technical Standards",
                        "full_expansion": expansion,
                        "definition": definition,
                        "field_application": f"Verified during live bench and field diagnostics in {course.title}.",
                        "available_from_tier_1": True,
                        "order": g_idx,
                    }
                    if qs.exists():
                        first = qs.first()
                        qs.exclude(pk=first.pk).delete()
                        for k, v in defaults.items():
                            setattr(first, k, v)
                        first.save()
                    else:
                        TradeGlossaryTerm.objects.create(course=course, term=term, **defaults)

                # Create / update automated MCQ Assessment Quiz for Tier 1 Foundation
                quiz, q_created = Quiz.objects.get_or_create(
                    trade_course=course,
                    tier="tier_1",
                    title=f"{course.title[:160]} — Foundation Diagnostic Assessment",
                    defaults={
                        "instructions": "Answer all diagnostic scenarios carefully. A minimum score of 70% verifies readiness for applied field practice.",
                        "quiz_type": "tier_exam",
                        "passing_score_percentage": 70,
                        "time_limit_minutes": 25,
                    },
                )
                if q_created:
                    created_quizzes += 1
                Question.objects.filter(quiz=quiz).delete()
                for q_order, (q_text, opt_a, opt_b, opt_c, opt_d, ans, expl) in enumerate(spec["questions"], start=1):
                    Question.objects.create(
                        quiz=quiz,
                        order=q_order,
                        is_scenario_question=True,
                        text=q_text,
                        option_a=opt_a,
                        option_b=opt_b,
                        option_c=opt_c,
                        option_d=opt_d,
                        correct_answer=ans,
                        explanation=expl,
                    )

            updated_courses += 1
            self.stdout.write(f"  ★ Deepened Flagship Track: {course.title}")

        self.stdout.write(
            self.style.SUCCESS(
                f"FLAGSHIP DEEPENING COMPLETE: {updated_courses} Flagship Courses Upgraded | {created_quizzes} New Diagnostic Quizzes Created."
            )
        )
