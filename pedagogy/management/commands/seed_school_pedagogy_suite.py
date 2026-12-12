from django.core.management.base import BaseCommand
from django.db import transaction
from pedagogy.models import PedagogicCourse, PedagogicModule, PedagogicLesson


SCHOOL_COURSES = [
    {
        "slug": "primary-numeracy-logic",
        "title": "Primary School Track 1: Foundational Numeracy, Place Value & Quantitative Reasoning",
        "pillar": "Primary School (Ages 6–11)",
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
        "slug": "primary-english-articulation",
        "title": "Primary School Track 2: Phonics, Reading Comprehension & Confident Speech (Articulation)",
        "pillar": "Primary School (Ages 6–11)",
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
        "slug": "jss-basic-science-lab",
        "title": "Junior Secondary (JSS 1–3) Track 1: Basic Science, Circuits & Everyday Lab Experiments",
        "pillar": "Junior Secondary (JSS 1–3)",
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
        "slug": "jss-digital-coding-logic",
        "title": "Junior Secondary (JSS 1–3) Track 2: Digital Literacy, Algorithmic Logic & Online Safety",
        "pillar": "Junior Secondary (JSS 1–3)",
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
        "slug": "sss-applied-physics-solar",
        "title": "Senior Secondary (SS 1–3) Track 1: Applied Physics, Solar Energy & Electronics (WAEC/NECO Lab)",
        "pillar": "SS 1–3 · Science Arm",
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
        "slug": "sss-entrepreneurship-career",
        "title": "Senior Secondary (SS 1–3) Track 2: Entrepreneurship, Bookkeeping & Career Communication",
        "pillar": "SS 1–3 · Commercial Arm",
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
    {
        "slug": "sss-arts-literature-government-rhetoric",
        "title": "Senior Secondary (Arts Arm): Literature-in-English, Government & Civic Oratory",
        "pillar": "SS 1–3 · Arts & Humanities Arm",
        "grade_level": "Senior_Secondary",
        "tier": "Foundation",
        "is_free_tier": True,
        "is_featured": True,
        "duration_hours": 15,
        "description": "Designed for SS 1–3 Arts & Humanities students: WAEC/NECO literary analysis, constitutional government concepts, essay structure, infused Articulation public speaking drills, and self-grading quizzes.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Have Arts students deliver their essay thesis statements aloud with calm authority and crisp final consonants before writing full WAEC paragraphs.",
        "required_tools": "WAEC Literature Text, Constitution Summary Sheet, Debate Cue Cards, Notebook",
        "modules": [
            {
                "title": "Module 1: Literary Devices, Constitutional Pillars & Persuasive Oratory",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Analyzing Metaphor, Irony & Separation of Powers with Clear Oratory",
                        "order": 1,
                        "estimated_minutes": 30,
                        "is_free_preview": True,
                        "learning_objectives": "• Distinguish metaphor, dramatic irony, and symbolism in WAEC Literature passages.\n• Explain the three arms of government (Legislature, Executive, Judiciary) clearly.\n• Deliver a 45-second persuasive argument with structured pauses.",
                        "why_it_matters": "Arts students succeed in Law, Mass Communication, International Relations, and Public Administration when analytical reading is paired with persuasive spoken articulation.",
                        "core_explanation": "In Literature, dramatic irony occurs when the audience knows a critical truth that a character does not. In Government, the Separation of Powers prevents tyranny by dividing state authority among the Legislature (makes laws), Executive (enforces laws), and Judiciary (interprets laws).",
                        "visual_diagram_code": '<svg width="340" height="110" viewBox="0 0 340 110" xmlns="http://www.w3.org/2000/svg"><rect x="10" y="18" width="100" height="74" rx="8" fill="#ede9fe" stroke="#6d28d9" stroke-width="2"/><text x="60" y="45" font-size="11" font-weight="bold" text-anchor="middle" fill="#4c1d95">LEGISLATURE</text><text x="60" y="68" font-size="11" text-anchor="middle" fill="#5b21b6">Makes Laws</text><rect x="120" y="18" width="100" height="74" rx="8" fill="#fce7f3" stroke="#be185d" stroke-width="2"/><text x="170" y="45" font-size="11" font-weight="bold" text-anchor="middle" fill="#831843">EXECUTIVE</text><text x="170" y="68" font-size="11" text-anchor="middle" fill="#9d174d">Enforces Laws</text><rect x="230" y="18" width="100" height="74" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="280" y="45" font-size="11" font-weight="bold" text-anchor="middle" fill="#78350f">JUDICIARY</text><text x="280" y="68" font-size="11" text-anchor="middle" fill="#92400e">Interprets Laws</text></svg>',
                        "step_by_step_guide": "1. Identify the literary device or constitutional principle in the prompt.\n2. Quote or cite one concrete textual example.\n3. Explain its effect on the audience or citizen in 2 clear sentences.\n4. Conclude with a concise summary statement.",
                        "safety_and_traps": "WAEC Arts Trap: Summarizing the plot of a novel instead of analyzing HOW the writer's diction and imagery create meaning.",
                        "real_life_scenario": "During an inter-school literary and debating competition, structured 3-point arguments win top judges' scores over loud, unstructured speeches.",
                        "practice_activity": "Write and read aloud a 4-sentence analytical paragraph explaining why an independent Judiciary protects citizens' fundamental human rights.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Diction & Stress: 'LEG-is-la-ture', 'ex-EC-u-tive', 'ju-DI-ci-ar-y', 'dra-MAT-ic I-ron-y'.\n2. Pacing Check: Speak at 130 words per minute with a full 1-second pause after your thesis sentence.",
                        "checkpoint_questions": "Q1. Which arm of government is constitutionally responsible for interpreting laws and adjudicating disputes?\nA) The Executive\nB) The Judiciary\nC) The Legislature\nD) The Civil Service\nAnswer: B - The Judiciary interprets laws and resolves constitutional and civil disputes.\n\nQ2. What defines dramatic irony in a stage play?\nA) Two characters fighting\nB) The audience knows a vital fact that the character on stage does not know\nC) A poem with 14 lines\nD) A happy ending\nAnswer: B - Dramatic irony creates tension because the audience possesses knowledge hidden from the character.",
                    }
                ],
            }
        ],
    },
    {
        "slug": "sss-commercial-accounting-commerce-ledgers",
        "title": "Senior Secondary (Commercial Arm): Financial Accounting, Commerce & Double-Entry",
        "pillar": "SS 1–3 · Commercial Arm",
        "grade_level": "Senior_Secondary",
        "tier": "Pro",
        "is_free_tier": False,
        "is_featured": True,
        "duration_hours": 16,
        "description": "Tailored for SS 1–3 Commercial students: WAEC/NECO Financial Accounting double-entry principles, Trial Balance verification, Commerce trade documents, and Articulation drills.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Drill the golden rule aloud: 'DEBIT the receiver, CREDIT the giver.' Every transaction has two equal sides.",
        "required_tools": "Two-Column Ledger Book, Ruler, Calculator, Trial Balance Worksheet",
        "modules": [
            {
                "title": "Module 1: Double-Entry Bookkeeping & Trial Balance Accuracy",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Mastering Debit & Credit Entries and Balancing Ledger Accounts",
                        "order": 1,
                        "estimated_minutes": 30,
                        "is_free_preview": True,
                        "learning_objectives": "• Apply double-entry rules to cash and credit transactions accurately.\n• Distinguish Assets, Liabilities, Capital, Revenue, and Expenses.\n• Articulate accounting terms ('DE-bit', 'CRE-dit', 'li-a-BIL-i-ties') with precision.",
                        "why_it_matters": "Double-entry accounting is the universal language of banking, auditing, corporate finance, and business ownership.",
                        "core_explanation": "Every financial transaction affects at least two accounts: one account is Debited (Dr) and another is Credited (Cr) by the exact same Naira amount. Assets and Expenses increase on the Debit side; Liabilities, Capital, and Revenue increase on the Credit side.",
                        "step_by_step_guide": "1. Identify the two accounts involved (e.g., Cash Account and Sales Account).\n2. Determine which account receives value (Debit Cash ₦25,000).\n3. Determine which account gives value (Credit Sales ₦25,000).\n4. Verify Total Debits equal Total Credits.",
                        "safety_and_traps": "WAEC Accounting Trap: Reversing Debit and Credit entries for Sales Returns (Returns Inwards = Debit) versus Purchases Returns (Returns Outwards = Credit).",
                        "real_life_scenario": "A school cooperative shop records ₦50,000 cash sales by Debiting Cash and Crediting Sales so its Trial Balance stays in exact equilibrium.",
                        "practice_activity": "Record 4 transactions (Capital introduced ₦100,000; Rent paid ₦20,000; Goods bought for cash ₦35,000; Cash sales ₦45,000) in T-accounts and extract a Trial Balance.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Golden Rule Chant: 'Assets and Expenses increase on the DE-bit; Liabilities, Capital, and Income increase on the CRE-dit.'\n2. Diction Check: 're-CEIV-a-bles', 'li-a-BIL-i-ties', 'de-pre-ci-A-tion'.",
                        "checkpoint_questions": "Q1. A business pays ₦15,000 cash for office stationery. Which double entry is correct?\nA) Debit Cash ₦15,000; Credit Stationery ₦15,000\nB) Debit Stationery Expense ₦15,000; Credit Cash ₦15,000\nC) Debit Capital ₦15,000; Credit Cash ₦15,000\nD) Credit both accounts\nAnswer: B - Stationery Expense increases (Debit) while the Cash asset decreases (Credit).\n\nQ2. What is the primary purpose of a Trial Balance?\nA) To calculate income tax\nB) To check the arithmetical accuracy of double-entry ledger postings\nC) To list staff names\nD) To replace the Balance Sheet\nAnswer: B - A Trial Balance confirms that Total Debits equal Total Credits.",
                    }
                ],
            }
        ],
    },
    {
        "slug": "sss-technical-drawing-applied-mechanics",
        "title": "Senior Secondary (Technical Arm): Technical Drawing, Orthographic Projection & Workshop Safety",
        "pillar": "SS 1–3 · Technical Arm",
        "grade_level": "Senior_Secondary",
        "tier": "Pro",
        "is_free_tier": False,
        "is_featured": True,
        "duration_hours": 18,
        "description": "Built for Technical Colleges and Secondary Technical arms: First & Third Angle Orthographic Projection, isometric sketching, vernier caliper reading, and workshop safety.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Emphasize line-weight discipline—construction lines must be faint (2H pencil) while outlines are crisp and dark (HB pencil).",
        "required_tools": "Drawing Board, Tee-Square, 30°/60° Set Squares, Compass, HB & 2H Pencils, Eraser",
        "modules": [
            {
                "title": "Module 1: Orthographic Projection, Scale & Precision Measurement",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: First-Angle vs. Third-Angle Orthographic Projection & Dimensioning",
                        "order": 1,
                        "estimated_minutes": 35,
                        "is_free_preview": True,
                        "learning_objectives": "• Project Front Elevation, Plan, and End Elevation accurately.\n• Distinguish First-Angle and Third-Angle projection symbols.\n• Articulate engineering drawing terms ('or-tho-GRAPH-ic', 'el-e-VA-tion', 'i-so-MET-ric').",
                        "why_it_matters": "Every civil engineer, architect, machinist, and fabricator reads orthographic blueprints before cutting metal, wood, or concrete.",
                        "core_explanation": "Orthographic projection represents a 3D object using flat 2D views at 90° to each other. In First-Angle projection (standard in WAEC/NABTEB), the Plan sits directly BELOW the Front Elevation.",
                        "step_by_step_guide": "1. Draw horizontal and vertical XY reference axes with a faint 2H pencil.\n2. Construct the Front Elevation in the upper quadrant.\n3. Project vertical construction lines downward to draw the Plan directly underneath.\n4. Project 45° miter lines to align the End Elevation cleanly.",
                        "safety_and_traps": "Technical Drawing Trap: Placing the Plan above the Front Elevation while labeling the sheet as First-Angle projection.",
                        "real_life_scenario": "A metal fabrication workshop in Nnewi or Owerri builds a custom machine guard directly from a 3-view orthographic drawing.",
                        "practice_activity": "Sketch a stepped L-block in isometric view, then project its Front Elevation and Plan in First-Angle projection with millimeter dimensions.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Engineering Diction: 'or-tho-GRAPH-ic pro-JEC-tion', 'per-pen-DIC-u-lar', 'di-MEN-sion-ing'.\n2. Oral Recall Rule: 'In First-Angle projection, the Plan goes BELOW the Front Elevation.'",
                        "checkpoint_questions": "Q1. In First-Angle orthographic projection, where is the Plan positioned relative to the Front Elevation?\nA) Directly above the Front Elevation\nB) Directly below the Front Elevation\nC) Inside the title block\nD) At a 30-degree slant\nAnswer: B - In First-Angle projection, looking from above projects the Plan onto the horizontal plane below the Front Elevation.\n\nQ2. Which pencil grade is best suited for faint construction lines before lining in outlines?\nA) 4B\nB) 2H\nC) 6B\nD) Charcoal\nAnswer: B - Hard leads like 2H produce thin, clean construction lines that erase without smudging.",
                    }
                ],
            }
        ],
    },
    {
        "slug": "sss-trade-vocational-solar-ict-craft-bridge",
        "title": "Senior Secondary (Trade & Vocational Arm): Solar Installation, Device Repair & Trade Mastery",
        "pillar": "SS 1–3 · Trade & Vocational Arm",
        "grade_level": "Senior_Secondary",
        "tier": "Foundation",
        "is_free_tier": True,
        "is_featured": True,
        "duration_hours": 18,
        "description": "Satisfies the NERDC Senior Secondary Trade/Entrepreneurship subject requirement: hands-on electrical/solar safety, smartphone & PC hardware diagnostics, and direct pathway into SkillsContinua Vocational Tier 1–3.",
        "guardian_guidance_notes": "TEACHER & PARENT SUPERVISION NOTE: Every SS student takes at least one Trade/Entrepreneurship subject for WAEC/NECO. This track gives students tangible diagnostic skills they can demonstrate immediately.",
        "required_tools": "Digital Multimeter, Insulated Screwdrivers, Safety Goggles, Trade Logbook",
        "modules": [
            {
                "title": "Module 1: Workshop Safety, Multimeter Diagnostics & Trade Readiness",
                "order": 1,
                "lessons": [
                    {
                        "title": "Lesson 1: Safe Voltage & Continuity Testing with a Digital Multimeter",
                        "order": 1,
                        "estimated_minutes": 30,
                        "is_free_preview": True,
                        "learning_objectives": "• Select DC Volts (V⎓), AC Volts (V~), and Continuity/Ohms (Ω) safely on a digital multimeter.\n• Test fuses, cables, and 12V batteries without blowing meter fuses.\n• Articulate workshop safety protocols clearly before touching live equipment.",
                        "why_it_matters": "Whether a student enters Electrical Installation, Solar PV, GSM Phone Repair, or Computer Hardware, safe multimeter testing is the #1 foundational trade skill.",
                        "core_explanation": "A digital multimeter measures Voltage (parallel across a source), Resistance/Continuity (with power OFF), and Current. Always verify probe placement (Black in COM, Red in VΩmA) before every test.",
                        "step_by_step_guide": "1. Inspect test leads for cracked insulation.\n2. Insert Black probe into COM and Red probe into VΩmA.\n3. Turn selector dial to DC Volts (20V range) to measure a 12V battery.\n4. Touch Red probe to (+) and Black probe to (-) and read steady voltage.",
                        "safety_and_traps": "Critical Safety Trap: Never measure Resistance (Ω) or Continuity on a live powered circuit—always disconnect power first.",
                        "real_life_scenario": "Testing a blown 13A plug fuse with the continuity buzzer identifies an open circuit in 2 seconds without guessing.",
                        "practice_activity": "Record open-circuit DC voltages of three household cells/batteries (1.5V AA, 9V block, 12V battery) in your Trade Practical Logbook.",
                        "interactive_activity_hint": "ARTICULATION & VOCAL RETENTION DRILL:\n1. Safety Callout: 'Black in COM, Red in Volts-Ohms; Power OFF before testing Continuity!'\n2. Diction Check: 'con-ti-NU-i-ty', 'in-su-LA-tion', 'di-ag-NOS-tics'.",
                        "checkpoint_questions": "Q1. Where must the black test lead always be plugged on a digital multimeter?\nA) 10A port\nB) COM (Common) port\nC) VΩmA port\nD) AC outlet\nAnswer: B - The black lead always connects to COM as the reference ground.\n\nQ2. What must you verify before switching a multimeter to Continuity or Resistance (Ω) mode?\nA) That the circuit is completely powered OFF\nB) That the battery is charging\nC) That the probes are wet\nD) That the room is dark\nAnswer: A - Testing resistance on a live voltage source can damage the meter and cause a short.",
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
