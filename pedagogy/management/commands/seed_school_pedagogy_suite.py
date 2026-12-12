from django.core.management.base import BaseCommand
from django.db import transaction
from pedagogy.models import PedagogicCourse, PedagogicModule, PedagogicLesson


SCHOOL_COURSES = [
    {
        "slug": "primary-numeracy-logic-quantitative-reasoning",
        "title": "Primary School Track 1: Foundational Numeracy, Place Value & Quantitative Reasoning",
        "pillar": "Pedagogy · Primary School (Ages 6–11)",
        "grade_level": "Primary",
        "tier": "Foundation",
        "is_free_tier": True,
        "is_featured": True,
        "duration_hours": 12,
        "description": "Designed for Primary 1–6 classrooms and home study: visual number-sense scaffolding, place value, fractions, word-problem decoding, infused Articulation read-aloud drills, and instant self-check quizzes.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Have the pupil read every number sentence aloud slowly before writing. Pause at syllable breaks (e.g., 'HUN-dreds', 'THOU-sands', 'NU-mer-a-tor') so spoken clarity locks the math concept into long-term memory.",
        "required_tools": "Place-Value Tens/Ones Counters, Ruler, Number Line Chart, Exercise Book, Pencil",
        "modules": [
            {
                "title": "Module 1: Place Value, Number Sense & Word-Problem Decoding",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Mastering Hundreds, Tens & Units Through Visual Grouping & Clear Speech",
                        "order": 1,
                        "estimated_minutes": 25,
                        "is_free_preview": True,
                        "learning_objectives": "• Break any 3-digit number into Hundreds, Tens, and Units accurately.\n• Articulate number names clearly without dropping final consonants.\n• Solve 2-step Nigerian Primary Common Entrance word problems.",
                        "why_it_matters": "Pupils who confuse place value struggle with carrying, borrowing, and Naira/Kobo money math later. Speaking each place-value column aloud eliminates digit-reversal errors.",
                        "core_explanation": "Every digit in a number has a home (its place value). In 347, the 3 lives in the Hundreds house (300), the 4 lives in the Tens house (40), and the 7 lives in the Units house (7). When we add 300 + 40 + 7, we rebuild 347.",
                        "visual_diagram_code": '<svg width="340" height="110" viewBox="0 0 340 110" xmlns="http://www.w3.org/2000/svg"><rect x="10" y="15" width="95" height="80" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/><text x="57" y="40" font-size="13" font-weight="bold" text-anchor="middle" fill="#1e3a8a">HUNDREDS</text><text x="57" y="72" font-size="26" font-weight="bold" text-anchor="middle" fill="#1d4ed8">3 (300)</text><rect x="122" y="15" width="95" height="80" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="169" y="40" font-size="13" font-weight="bold" text-anchor="middle" fill="#14532d">TENS</text><text x="169" y="72" font-size="26" font-weight="bold" text-anchor="middle" fill="#15803d">4 (40)</text><rect x="234" y="15" width="95" height="80" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="281" y="40" font-size="13" font-weight="bold" text-anchor="middle" fill="#78350f">UNITS</text><text x="281" y="72" font-size="26" font-weight="bold" text-anchor="middle" fill="#b45309">7 (7)</text></svg>',
                        "step_by_step_guide": "1. Write the target number (e.g., 582) in large digits.\n2. Draw three boxes labeled H (Hundreds), T (Tens), and U (Units) from left to right.\n3. Place 2 in Units, 8 in Tens, and 5 in Hundreds.\n4. Expand the number: 500 + 80 + 2.\n5. Check by adding the expanded parts back together.",
                        "safety_and_traps": "Common Trap: Writing 'five hundred and eight-two' instead of 'five hundred and eighty-two'. Always pronounce the '-ty' ending on Tens (twen-TY, thir-TY, eigh-TY).",
                        "real_life_scenario": "A pupil buys a notebook for ₦250 and a pen for ₦130 in Owerri. Grouping Hundreds (₦200 + ₦100 = ₦300) and Tens (₦50 + ₦30 = ₦80) gives ₦380 mentally in 3 seconds.",
                        "practice_activity": "Write down the ages and birth years of 3 family members. Expand each 3-digit or 4-digit number into Thousands, Hundreds, Tens, and Units and read them aloud to your teacher or parent.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Breath & Posture: Sit upright, take a steady breath, and clap once on each stressed syllable:\n   • HUN-dreds (2 beats)\n   • THOU-sands (2 beats)\n   • EX-pand-ed FORM (4 beats)\n2. Read-Aloud Retention Check: Say aloud 3 times clearly: 'In five hundred and eighty-two, the value of eight is eighty tens.'",
                        "checkpoint_questions": "Q1. What is the true place value of the digit 6 in the number 469?\nA) 6 Units\nB) 60 (Six Tens)\nC) 600 (Six Hundreds)\nD) 46\nAnswer: B - The digit 6 sits in the middle Tens column, representing 60.\n\nQ2. Which expanded form correctly matches 705?\nA) 70 + 5\nB) 700 + 50\nC) 700 + 0 + 5\nD) 7 + 0 + 5\nAnswer: C - There are 7 Hundreds (700), 0 Tens, and 5 Units.\n\nQ3. Why do we pronounce the '-ty' ending clearly in numbers like 40 and 80?\nA) To speak faster\nB) To distinguish Tens (e.g., for-TY) from Teens (four-TEEN)\nC) Because zeros are silent\nD) Only for Spelling Bee\nAnswer: B - Crisp articulation prevents confusion between 14 and 40 during oral math drills.",
                    },
                    {
                        "title": "Lesson 2: Fractions, Equal Sharing & Visual Bar Models",
                        "order": 2,
                        "estimated_minutes": 25,
                        "is_free_preview": True,
                        "learning_objectives": "• Identify Numerator and Denominator using visual bar models.\n• Compare unit fractions (1/2 vs 1/4) without guessing.\n• Articulate fraction terms ('NU-mer-a-tor', 'de-NOM-i-na-tor') accurately.",
                        "why_it_matters": "Fractions bridge basic arithmetic and secondary algebra. Visual bar models prevent pupils from thinking 1/8 is larger than 1/4.",
                        "core_explanation": "A fraction shows equal parts of one whole object. The bottom number (Denominator) tells how many equal slices the whole was cut into. The top number (Numerator) counts how many slices you hold.",
                        "step_by_step_guide": "1. Draw one rectangle representing a whole loaf of bread.\n2. Divide it into 4 equal vertical parts (Denominator = 4).\n3. Shade 3 parts to show 3/4 (Numerator = 3).\n4. Compare with a bar cut into 2 equal parts (1/2 = 2/4).",
                        "safety_and_traps": "Common Trap: Thinking 1/5 is bigger than 1/3 because 5 is bigger than 3. More cuts mean smaller slices!",
                        "real_life_scenario": "Sharing an orange equally among 4 pupils gives each pupil 1/4 (one-quarter), whereas sharing among 2 pupils gives 1/2 (one-half).",
                        "practice_activity": "Fold a sheet of paper into 2 equal halves, then fold again into 4 equal quarters. Label each section 1/4 and explain why 2/4 equals 1/2.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Syllable Drill: Pronounce slowly: 'NU-mer-a-tor is UP (North); de-NOM-i-na-tor is DOWN.'\n2. Oral Mastery Check: Explain aloud in one clear sentence why 1/2 of a cake is larger than 1/4 of the same cake.",
                        "checkpoint_questions": "Q1. In the fraction 3/8, what does the denominator 8 tell us?\nA) 8 slices were eaten\nB) The whole object was divided into 8 equal parts\nC) There are 8 whole cakes\nD) 3 plus 8\nAnswer: B - The denominator always shows the total number of equal parts in one whole.\n\nQ2. Which fraction gives a larger share of the same orange?\nA) 1/2\nB) 1/4\nC) 1/6\nD) 1/8\nAnswer: A - Fewer equal cuts mean each piece is larger.",
                    },
                ],
            }
        ],
    },
    {
        "slug": "primary-english-phonics-reading-articulation",
        "title": "Primary School Track 2: Phonics, Reading Comprehension & Confident Speech (Articulation)",
        "pillar": "Pedagogy · Primary School (Ages 6–11)",
        "grade_level": "Primary",
        "tier": "Foundation",
        "is_free_tier": True,
        "is_featured": True,
        "duration_hours": 12,
        "description": "Builds crisp English diction, vowel/consonant clarity, reading comprehension, and confident classroom storytelling for Primary pupils.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Model each vowel and final consonant sound at a calm pace. Praise clarity over speed—a child who speaks clearly reads and spells with far higher accuracy.",
        "required_tools": "Short Story Passage, Pocket Mirror, Exercise Book, Timer",
        "modules": [
            {
                "title": "Module 1: Clear Diction, Vowel Distinction & Story Comprehension",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Short vs. Long Vowel Sounds & Crisp Final Consonants",
                        "order": 1,
                        "estimated_minutes": 20,
                        "is_free_preview": True,
                        "learning_objectives": "• Distinguish short and long vowel pairs (ship/sheep, full/fool, cut/cart).\n• Pronounce final consonants (-t, -d, -k, -p) clearly in everyday speech.\n• Answer 3 literal and inferential comprehension questions.",
                        "why_it_matters": "Clear pronunciation directly improves spelling, listening comprehension, and pupil confidence during oral assemblies and debates.",
                        "core_explanation": "English vowels change word meaning depending on vowel length and mouth shape. Holding a long vowel slightly longer and touching the tongue tip for final 't' and 'd' sounds makes spoken English effortless to understand.",
                        "step_by_step_guide": "1. Practice minimal pairs slowly: ship / sheep, bit / beat, pull / pool.\n2. Touch the roof of your mouth behind your upper teeth for final 't' in 'cat, mat, fast'.\n3. Read the short passage aloud with a 1-second pause at every full stop.",
                        "safety_and_traps": "Common Trap: Swallowing final consonants ('fas' instead of 'fast', 'boo' instead of 'book').",
                        "real_life_scenario": "During a school assembly news report, crisp consonant endings let every pupil in the back row hear every word clearly without shouting.",
                        "practice_activity": "Read a 5-sentence paragraph from your reader aloud while holding a finger lightly near your lips to feel clean 'p', 'b', and 't' bursts.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Minimal Pair Echo: Repeat 3 times: 'The big SHIP carried six white SHEEP across the deep sea.'\n2. Consonant Crispness: 'Pat kept ten crisp tickets in his pocket.'",
                        "checkpoint_questions": "Q1. Which word pair shows a short vowel followed by a long vowel?\nA) cat / bat\nB) ship / sheep\nC) pen / men\nD) dog / log\nAnswer: B - 'Ship' uses a short /ɪ/ sound while 'sheep' uses a long /iː/ sound.\n\nQ2. What should a reader do when reaching a full stop (.) in a passage?\nA) Rush immediately into the next line\nB) Pause calmly for one beat and take a steady breath\nC) Skip the next word\nD) Whisper\nAnswer: B - Pausing at punctuation improves listener comprehension and vocal pacing.",
                    }
                ],
            }
        ],
    },
    {
        "slug": "jss-basic-science-electricity-lab-foundations",
        "title": "Junior Secondary (JSS 1–3) Track 1: Basic Science, Circuits & Everyday Lab Experiments",
        "pillar": "Pedagogy · Junior Secondary (Ages 12–14)",
        "grade_level": "Junior_Secondary",
        "tier": "Foundation",
        "is_free_tier": True,
        "is_featured": True,
        "duration_hours": 15,
        "description": "BECE-ready Junior Secondary Basic Science & Technology: matter & energy, simple DC electrical circuits, safe lab measurement, infused Articulation terminology drills, and interactive self-tests.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Use only low-voltage 1.5V–9V dry-cell batteries for JSS circuit experiments—never wall AC sockets. Have students explain WHY a closed loop lights a bulb in their own spoken words.",
        "required_tools": "1.5V AA Battery, Torch Bulb, Insulated Copper Wire, Switch, Ruler",
        "modules": [
            {
                "title": "Module 1: Simple Electrical Circuits, Conductors & Energy Conversion",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Closed vs. Open Circuits, Conductors & Energy Transformation",
                        "order": 1,
                        "estimated_minutes": 30,
                        "is_free_preview": True,
                        "learning_objectives": "• Build and trace a complete closed DC circuit using a cell, switch, and lamp.\n• Classify conductors and insulators accurately for BECE Basic Science.\n• Articulate scientific terms ('CIR-cuit', 'con-DUC-tor', 'IN-su-la-tor') clearly.",
                        "why_it_matters": "Every home appliance, solar lantern, and phone charger relies on a complete closed circuit. Mastering circuit logic in JSS prepares students for Senior Secondary Physics and practical electronics.",
                        "core_explanation": "Electric current only flows when there is a complete, unbroken conductive path (a closed circuit) from the positive terminal of a battery, through the load (bulb), and back to the negative terminal. Opening a switch creates an air gap (an insulator) that stops current immediately.",
                        "visual_diagram_code": '<svg width="340" height="120" viewBox="0 0 340 120" xmlns="http://www.w3.org/2000/svg"><rect x="20" y="20" width="300" height="80" rx="10" fill="none" stroke="#16a34a" stroke-width="3"/><rect x="10" y="45" width="36" height="30" rx="4" fill="#1e293b"/><text x="28" y="64" font-size="11" font-weight="bold" text-anchor="middle" fill="#facc15">1.5V</text><circle cx="170" cy="20" r="14" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/><text x="170" y="24" font-size="10" font-weight="bold" text-anchor="middle" fill="#854d0e">BULB</text><rect x="285" y="48" width="50" height="24" rx="4" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5"/><text x="310" y="64" font-size="10" font-weight="bold" text-anchor="middle" fill="#1e3a8a">SWITCH</text><text x="170" y="114" font-size="11" font-weight="bold" text-anchor="middle" fill="#15803d">CLOSED LOOP = CURRENT FLOWS</text></svg>',
                        "step_by_step_guide": "1. Connect one copper wire from the positive (+) terminal of a 1.5V battery to one terminal of a small bulb.\n2. Connect a second wire from the other bulb terminal to a switch.\n3. Connect a third wire from the switch back to the negative (-) terminal.\n4. Close the switch and observe the chemical energy in the cell converting into electrical, light, and heat energy.",
                        "safety_and_traps": "Safety Rule: Never connect a wire directly from (+) to (-) without a bulb or resistor—that creates a short circuit that overheats the battery. Never experiment with 230V mains wall sockets.",
                        "real_life_scenario": "When a rechargeable torch fails to light even with a charged battery, a loose spring at the negative cap has created an open circuit.",
                        "practice_activity": "Test 5 safe classroom items (coin, plastic ruler, pencil lead/graphite, rubber eraser, aluminum foil) in your 1.5V test loop and record which ones conduct electricity.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Scientific Diction: Pronounce clearly:\n   • 'CIR-cuit' (sounds like SIR-kit, not 'sir-kyoot')\n   • 'con-DUC-tor' (stress second syllable)\n   • 'IN-su-la-tor' (stress first syllable)\n2. Oral Explanation Drill: Speak aloud for 20 seconds explaining the energy chain: Chemical energy -> Electrical energy -> Light + Heat energy.",
                        "checkpoint_questions": "Q1. Why does a torch bulb go off immediately when you open the switch?\nA) The battery runs out of chemicals\nB) Opening the switch creates an air gap (open circuit) that breaks the conductive path\nC) The copper wire turns into plastic\nD) Voltage doubles\nAnswer: B - Electric current requires an unbroken closed loop to flow.\n\nQ2. Which of these materials is an electrical insulator?\nA) Copper wire\nB) Aluminum foil\nC) Dry plastic ruler\nD) Silver coin\nAnswer: C - Dry plastic does not allow free electrons to flow easily.\n\nQ3. What energy transformation occurs inside a lit battery-powered bulb?\nA) Light to chemical\nB) Chemical to electrical, then to light and heat\nC) Sound to magnetic\nD) Nuclear to mechanical\nAnswer: B - Stored chemical energy in the cell becomes electrical energy, producing light and heat in the filament/LED.",
                    }
                ],
            }
        ],
    },
    {
        "slug": "jss-digital-literacy-coding-logic-cyber-safety",
        "title": "Junior Secondary (JSS 1–3) Track 2: Digital Literacy, Algorithmic Logic & Online Safety",
        "pillar": "Pedagogy · Junior Secondary (Ages 12–14)",
        "grade_level": "Junior_Secondary",
        "tier": "Pro",
        "is_free_tier": False,
        "is_featured": True,
        "duration_hours": 15,
        "description": "Prepares JSS students for BECE Computer Studies and modern problem-solving: algorithms, flowcharts, file organization, spreadsheet formulas, and cyber hygiene.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Have students trace algorithms on paper before touching a keyboard. Clear verbal sequencing ('IF condition is true, THEN action A, ELSE action B') builds strong coding logic.",
        "required_tools": "Notebook, Flowchart Shapes Template, Computer or Smartphone Browser",
        "modules": [
            {
                "title": "Module 1: Algorithms, Flowcharts & Conditional Logic",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Writing Step-by-Step Algorithms & IF/ELSE Decision Trees",
                        "order": 1,
                        "estimated_minutes": 30,
                        "is_free_preview": True,
                        "learning_objectives": "• Define an algorithm and write unambiguous step-by-step instructions.\n• Trace IF / ELSE decision branches used in real software.\n• Articulate technical terms ('AL-go-rithm', 'con-DI-tion-al', 'de-BUG-ging').",
                        "why_it_matters": "Every mobile app, ATM machine, and exam-grading portal runs on algorithms and IF/ELSE conditions.",
                        "core_explanation": "An algorithm is a finite, ordered sequence of clear instructions that solves a problem. Computers do not guess—if a step is missing or out of order, a bug occurs.",
                        "step_by_step_guide": "1. Define the Input (e.g., student exam score).\n2. Apply the Decision Rule: IF score >= 50, print 'PASS'; ELSE print 'RETAKE'.\n3. Test with edge cases (49, 50, 51) to verify accuracy.",
                        "safety_and_traps": "Common Trap: Writing vague steps like 'check the score' without stating the exact pass threshold (>= 50).",
                        "real_life_scenario": "An automated school CBT portal grades 300 JSS students in 1 second using the exact IF/ELSE algorithm you just wrote.",
                        "practice_activity": "Write a 6-step algorithm for safely shutting down a school computer lab at the end of the day.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Diction Practice: 'AL-go-rithm', 'con-DI-tion-al', 'de-BUG-ging'.\n2. Oral Logic Check: Read your IF/ELSE rule aloud clearly so a classmate can act it out step by step.",
                        "checkpoint_questions": "Q1. What is an algorithm in computer studies?\nA) A brand of laptop\nB) A finite, step-by-step set of instructions to solve a problem\nC) A computer virus\nD) A monitor cable\nAnswer: B - Algorithms are ordered, unambiguous problem-solving steps.\n\nQ2. Using the rule 'IF score >= 50 THEN Pass ELSE Retake', what happens to a student who scores 50?\nA) Retake\nB) Pass\nC) Error\nD) Score is deleted\nAnswer: B - '>=' means greater than OR equal to 50.",
                    }
                ],
            }
        ],
    },
    {
        "slug": "sss-applied-physics-solar-electronics-waec-lab",
        "title": "Senior Secondary (SS 1–3) Track 1: Applied Physics, Solar Energy & Electronics (WAEC/NECO Lab)",
        "pillar": "Pedagogy · Senior Secondary (Ages 15–18)",
        "grade_level": "Senior_Secondary",
        "tier": "Pro",
        "is_free_tier": False,
        "is_featured": True,
        "duration_hours": 18,
        "description": "Bridges WAEC/NECO Senior Secondary Physics theory with real engineering: Ohm's Law, series/parallel resistance, solar PV panel sizing, and multimeter diagnostics.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Require students to state SI units (Volts, Amperes, Ohms, Watts) aloud on every calculation. Connecting textbook Ohm's Law to real solar panels transforms exam performance.",
        "required_tools": "Scientific Calculator, Graph Paper, Digital Multimeter (optional), Physics Practical Manual",
        "modules": [
            {
                "title": "Module 1: Ohm's Law, Electrical Power & Solar Load Calculations",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Applying V = IR & P = IV to WAEC Practicals and Solar Sizing",
                        "order": 1,
                        "estimated_minutes": 35,
                        "is_free_preview": True,
                        "learning_objectives": "• Calculate Voltage (V), Current (I), Resistance (R), and Power (P) with full SI units.\n• Size a solar panel and battery bank for a Senior Secondary ICT study room.\n• Articulate physics definitions clearly for oral practical appraisals.",
                        "why_it_matters": "Ohm's Law (V = IR) and Electrical Power (P = IV) appear in nearly every WAEC/NECO Physics paper and form the foundation of electrical and solar engineering.",
                        "core_explanation": "Voltage (V, in Volts) is the electrical pressure pushing charge; Current (I, in Amperes) is the rate of charge flow; Resistance (R, in Ohms) opposes flow. Power (P = I × V, in Watts) measures energy transferred per second.",
                        "step_by_step_guide": "1. List known quantities with SI units (e.g., V = 12 V, R = 4 Ω).\n2. Rearrange Ohm's Law: I = V / R = 12 / 4 = 3.0 A.\n3. Compute Power dissipated: P = I × V = 3.0 × 12 = 36 W.\n4. Multiply Watts by hours to get daily Watt-Hours (Wh).",
                        "safety_and_traps": "WAEC Exam Trap: Forgetting to convert milliamperes (mA) to Amperes (divide by 1,000) or minutes to seconds before calculating energy E = I × V × t.",
                        "real_life_scenario": "A Senior Secondary physics lab runs four 15W LED lamps (60W total) on a 12V battery. Current drawn is I = P / V = 60 / 12 = 5.0 A.",
                        "practice_activity": "Calculate the total daily Watt-Hours (Wh) required to run a 60W laptop and two 15W bulbs for 4 hours every evening.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Precision Diction: 'Potential DIF-fer-ence is measured in VOLTS; e-LEC-tric CUR-rent is measured in AM-peres; re-SIS-tance is measured in OHMS.'\n2. Oral Formula Recall: State all three forms of Ohm's Law aloud without looking at your notes.",
                        "checkpoint_questions": "Q1. A 12V battery drives a current of 2.5A through a resistor. What is the resistance?\nA) 30.0 Ω\nB) 4.8 Ω\nC) 9.5 Ω\nD) 0.21 Ω\nAnswer: B - Using R = V / I = 12V / 2.5A = 4.8 Ω.\n\nQ2. How much electrical power is consumed by a 24V DC fan drawing 3A?\nA) 8 W\nB) 27 W\nC) 72 W\nD) 21 W\nAnswer: C - Power P = I × V = 3A × 24V = 72 W.",
                    }
                ],
            }
        ],
    },
    {
        "slug": "sss-entrepreneurship-financial-literacy-career-readiness",
        "title": "Senior Secondary (SS 1–3) Track 2: Entrepreneurship, Bookkeeping & Career Communication",
        "pillar": "Pedagogy · Senior Secondary (Ages 15–18)",
        "grade_level": "Senior_Secondary",
        "tier": "Pro",
        "is_free_tier": False,
        "is_featured": True,
        "duration_hours": 15,
        "description": "Equips SS 1–3 students with practical bookkeeping, unit-cost profit math, university/scholarship interview articulation, and digital portfolio readiness.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Have students pitch a micro-business idea in 60 seconds using clear structure: Problem, Solution, Unit Cost, and Selling Price.",
        "required_tools": "Cashbook Ledger Sheet, Calculator, Career Portfolio Notebook",
        "modules": [
            {
                "title": "Module 1: Unit Economics, Cashbook Discipline & Executive Pitching",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Unit Cost, Gross Margin & Delivering a 60-Second Clear Pitch",
                        "order": 1,
                        "estimated_minutes": 30,
                        "is_free_preview": True,
                        "learning_objectives": "• Separate direct unit costs from fixed overhead costs.\n• Calculate gross profit and percentage margin accurately.\n• Deliver a structured 60-second presentation with calm pacing and clear diction.",
                        "why_it_matters": "Students who understand unit margins and communicate with clarity stand out in university admissions, youth enterprise grants, and early careers.",
                        "core_explanation": "Revenue is total money collected from sales, NOT profit. True Gross Profit equals Selling Price minus Direct Cost of Goods Sold (COGS).",
                        "step_by_step_guide": "1. Sum all direct material costs per item (e.g., ₦350).\n2. Set a fair selling price (e.g., ₦500).\n3. Calculate unit gross profit: ₦500 - ₦350 = ₦150.\n4. Calculate margin: (₦150 / ₦500) × 100 = 30%.",
                        "safety_and_traps": "Common Trap: Spending daily sales cash before setting aside replacement stock money, which collapses small ventures within weeks.",
                        "real_life_scenario": "A student baking chin-chin for school inter-house sports tracks flour, oil, sugar, and packaging per pack so every sale builds real savings.",
                        "practice_activity": "Draft a 4-column Cashbook (Date, Description, Cash In, Cash Out) for a hypothetical ₦10,000 school enterprise project.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Executive Diction: 'REV-e-nue is total sales; PROF-it is what remains after all costs are paid.'\n2. 60-Second Pitch Drill: Present your product idea aloud with a 1-second pause between Problem, Solution, and Price.",
                        "checkpoint_questions": "Q1. If a student produces a craft item for ₦600 in materials and sells it for ₦900, what is the unit gross profit?\nA) ₦1,500\nB) ₦600\nC) ₦300\nD) ₦900\nAnswer: C - Gross Profit = Selling Price (₦900) minus Direct Cost (₦600) = ₦300.\n\nQ2. Why must an entrepreneur separate replacement capital from personal spending?\nA) To avoid paying suppliers\nB) So the business can restock inventory continuously without running out of cash\nC) Because cashbooks are optional\nD) To lower product quality\nAnswer: B - Protecting working capital keeps operations sustainable.",
                    }
                ],
            }
        ],
    },
]


class Command(BaseCommand):
    help = "Seeds 6 Primary, Junior Secondary (JSS), and Senior Secondary (SS) courses with infused Articulation & interactive quizzes."

    @transaction.atomic
    def handle(self, *args, **options):
        created_courses = 0
        created_lessons = 0
        for c_data in SCHOOL_COURSES:
            modules_data = c_data.pop("modules")
            course, created = PedagogicCourse.objects.update_or_create(
                slug=c_data["slug"],
                defaults=c_data,
            )
            if created:
                created_courses += 1
            for m_data in modules_data:
                lessons_data = m_data.pop("lessons")
                mod, _ = PedagogicModule.objects.update_or_create(
                    course=course,
                    order=m_data["order"],
                    defaults={"title": m_data["title"]},
                )
                for l_data in lessons_data:
                    _, l_created = PedagogicLesson.objects.update_or_create(
                        module=mod,
                        order=l_data["order"],
                        defaults=l_data,
                    )
                    if l_created:
                        created_lessons += 1
        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded School Pedagogy Suite (+{created_courses} new courses, +{created_lessons} new lessons; {PedagogicCourse.objects.count()} total Pedagogy courses)."
            )
        )
