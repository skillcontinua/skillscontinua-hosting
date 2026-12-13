from django.core.management.base import BaseCommand
from django.db import transaction
from pedagogy.models import PedagogicCourse, PedagogicModule, PedagogicLesson


# Complete 34-Subject Official School Curriculum Catalog (NERDC / WAEC WASSCE / NECO / Cambridge IGCSE)
SCHOOL_SUBJECTS = [
    # ================= PRIMARY SCHOOL (GRADES 1–6) =================
    {
        "slug": "pri-mathematics-quantitative",
        "title": "Primary Mathematics & Quantitative Reasoning (Grades 1–6)",
        "grade_level": "Primary",
        "pillar": "Primary · Core Subject",
        "hours": 18,
        "desc": "NERDC & Cambridge Primary Mathematics: Place Value, Fractions, Decimals, Naira/Currency Math, Geometry, Measurement, and Quantitative Reasoning.",
        "guidance": "Use counters, bottle tops, or number lines for concrete counting before abstract drills. Have pupils read numbers aloud clearly.",
        "modules": [
            ("Module 1: Number Sense, Place Value & Basic Operations", "Expanded Notation (HTU), Addition/Subtraction with Regrouping, Multiplication Tables & Long Division",
             "Place value determines what each digit is worth based on its position (Hundreds, Tens, Units). Regrouping (borrowing/carrying) keeps base-10 columns balanced.",
             "1. Write 4,825 as 4,000 + 800 + 20 + 5.\n2. Align Units under Units and Tens under Tens before adding.\n3. Check subtraction by adding the answer back to the smaller number.",
             "ARTICULATION DRILL: Pronounce 'THOU-sands, HUN-dreds, TENS, U-nits' and read '4,825' without saying 'and' between thousands and hundreds.",
             "Q1. What is the place value of 7 in 3,742?\nA) 7 Units\nB) 70 (Tens)\nC) 700 (Hundreds)\nD) 7,000 (Thousands)\nAnswer: C - 7 sits in the hundreds column (700).\n\nQ2. Which number comes next in the Quantitative sequence: 4, 9, 16, 25, ___?\nA) 30\nB) 36\nC) 32\nD) 49\nAnswer: B - These are consecutive square numbers (2², 3², 4², 5², 6² = 36)."),
            ("Module 2: Fractions, Decimals, Percentages & Money Math", "Equivalent Fractions, Converting Fractions to Decimals, and Naira/Currency Change Calculations",
             "A fraction represents equal parts of a whole (numerator over denominator). Converting to hundredths links fractions directly to decimals and percentages.",
             "1. Find common denominators before adding unlike fractions.\n2. Convert 1/4 = 0.25 = 25%.\n3. Subtract total item cost from cash tendered to compute exact balance.",
             "ARTICULATION DRILL: Distinguish 'FIFTHS' from 'FIF-ty' and 'QUAR-ter' from 'FOUR-teen' with crisp consonant endings.",
             "Q1. What is 3/4 expressed as a percentage?\nA) 34%\nB) 75%\nC) 25%\nD) 43%\nAnswer: B - (3 ÷ 4) × 100 = 75%.\n\nQ2. A pupil buys books for ₦650 and pays with ₦1,000. What is the balance?\nA) ₦450\nB) ₦350\nC) ₦250\nD) ₦150\nAnswer: B - ₦1,000 − ₦650 = ₦350."),
            ("Module 3: Plane Shapes, Perimeter, Area & Time Measurement", "Properties of Triangles/Rectangles, Perimeter vs. Area, and Reading Analog & Digital Clocks",
             "Perimeter measures the total boundary distance around a shape; Area measures the flat surface inside (Length × Width).",
             "1. Measure all sides in identical units (cm or m) before computing.\n2. Perimeter of rectangle = 2(L + W); Area = L × W.\n3. Read minutes past/to the hour on an analog clock face.",
             "ARTICULATION DRILL: State aloud: 'pe-RIM-e-ter measures the edge in centimeters; AR-e-a measures the surface in square centimeters.'",
             "Q1. Find the area of a classroom blackboard measuring 3 m by 2 m.\nA) 5 m²\nB) 6 m²\nC) 10 m²\nD) 12 m²\nAnswer: B - Area = 3 m × 2 m = 6 m².\n\nQ2. How many minutes are in 2 hours and 15 minutes?\nA) 120 minutes\nB) 135 minutes\nC) 215 minutes\nD) 75 minutes\nAnswer: B - (2 × 60) + 15 = 135 minutes."),
        ],
    },
    {
        "slug": "pri-english-phonics-verbal",
        "title": "Primary English Studies, Phonics & Verbal Reasoning (Grades 1–6)",
        "grade_level": "Primary",
        "pillar": "Primary · Core Subject",
        "hours": 18,
        "desc": "NERDC & Cambridge Primary English: Synthetic Phonics, Parts of Speech, Reading Comprehension, Composition & Verbal Reasoning.",
        "guidance": "Model slow, clear vowel and consonant sounds first, then have pupils echo in chorus and individually.",
        "modules": [
            ("Module 1: Synthetic Phonics, Vowel Purity & Consonant Blends", "Short vs. Long Vowels, Digraphs (sh, ch, th, ph), and Silent Letters",
             "Clear English diction depends on distinguishing short vowels (/ɪ/ in ship) from long vowels (/iː/ in sheep) and voicing final consonants.",
             "1. Practice minimal pairs aloud: ship/sheep, bit/beat, cot/caught.\n2. Blend consonant clusters cleanly: br-, cl-, str-.\n3. Identify silent letters in know, write, listen, honest.",
             "ARTICULATION DRILL: 'She sells bright blue books while honest pupils listen carefully.'",
             "Q1. Which word contains a long vowel sound?\nA) Sit\nB) Seat\nC) Bit\nD) Cot\nAnswer: B - 'Seat' has the long /iː/ vowel sound.\n\nQ2. Which letter is silent in 'WRITE'?\nA) W\nB) R\nC) I\nD) T\nAnswer: A - The initial 'W' is silent."),
            ("Module 2: Parts of Speech, Tenses & Punctuation Mastery", "Nouns, Pronouns, Verbs, Adjectives, Simple Present/Past/Future Tenses & Capitalization",
             "Every complete English sentence pairs a subject (noun/pronoun) with an action or state (verb) and ends with proper punctuation.",
             "1. Capitalize proper nouns (names of people, cities, days, months).\n2. Match singular subjects with singular verbs.\n3. Use rising pitch for questions (?) and falling pitch for statements (.).",
             "ARTICULATION DRILL: Contrast statement vs. question intonation: 'The bell has rung.' vs 'Has the bell rung?'",
             "Q1. Which word is an adjective in: 'The diligent pupil answered quickly'?\nA) diligent\nB) pupil\nC) answered\nD) quickly\nAnswer: A - 'Diligent' describes the noun 'pupil'.\n\nQ2. Choose the correct past tense verb: 'Yesterday, we ___ to the library.'\nA) go\nB) goes\nC) went\nD) going\nAnswer: C - 'Went' is the simple past tense of 'go'."),
            ("Module 3: Reading Comprehension, Synonyms & Verbal Reasoning", "Finding Main Ideas, Context Clues, Synonyms/Antonyms & Word Analogies",
             "Strong readers extract the main idea of each paragraph and infer unfamiliar vocabulary from surrounding context clues.",
             "1. Read the questions first so you know what details to hunt for.\n2. Underline key facts in the passage.\n3. Solve analogies by naming the relationship (e.g., Hot is to Cold as Day is to Night).",
             "ARTICULATION DRILL: Read a 4-sentence paragraph aloud with a 1-second pause at every full stop and half-second pause at every comma.",
             "Q1. Complete the verbal analogy: Doctor is to Hospital as Teacher is to ___.\nA) Market\nB) School\nC) Court\nD) Farm\nAnswer: B - A teacher works in a school just as a doctor works in a hospital.\n\nQ2. Which word is closest in meaning (synonym) to 'ENORMOUS'?\nA) Tiny\nB) Huge\nC) Slow\nD) Quiet\nAnswer: B - 'Enormous' means extremely large or huge."),
        ],
    },
    {
        "slug": "pri-basic-science-technology",
        "title": "Primary Basic Science & Technology (Grades 1–6)",
        "grade_level": "Primary",
        "pillar": "Primary · STEM",
        "hours": 16,
        "desc": "NERDC Primary Basic Science & Technology: Living & Non-Living Things, Human Body Systems, Weather, Soil, Simple Machines & Hygiene.",
        "guidance": "Connect every concept to observable things in the school compound—plants, soil samples, levers, and weather.",
        "modules": [
            ("Module 1: Living Things, Plant Parts & Human Body Hygiene", "Characteristics of Living Things (MR NIGER D), Root/Stem/Leaf Functions & Sense Organs",
             "Living things move, respire, sense, grow, reproduce, excrete, and feed. Plants make food in green leaves using sunlight (photosynthesis).",
             "1. Compare a potted plant with a stone using the 7 life processes.\n2. Identify roots (absorb water), stem (supports/transports), and leaves (make food).\n3. Practice daily handwashing and dental hygiene.",
             "ARTICULATION DRILL: 'pho-to-SYN-the-sis', 'res-pi-RA-tion', 'ex-CRE-tion', 'hy-GIENE'.",
             "Q1. Which part of a flowering plant absorbs water and mineral salts from the soil?\nA) Leaf\nB) Flower\nC) Root\nD) Fruit\nAnswer: C - Roots anchor the plant and absorb water/minerals.\n\nQ2. Which organ pumps blood around the human body?\nA) Lungs\nB) Heart\nC) Stomach\nD) Brain\nAnswer: B - The heart pumps oxygenated and deoxygenated blood continuously."),
            ("Module 2: Soil Types, Water Purification & Weather Instruments", "Sandy, Loamy & Clay Soil, Boiling/Filtration of Water & Rain Gauge / Wind Vane",
             "Loamy soil combines sand, clay, and humus, making it best for farming. Clean water prevents waterborne illnesses like cholera and typhoid.",
             "1. Rub moist samples of sandy, clay, and loamy soil to compare texture.\n2. Demonstrate filtering muddy water through clean cloth/sand and boiling.\n3. Record daily rainfall and wind direction.",
             "ARTICULATION DRILL: 'LOAM-y soil retains moisture while allowing air to reach plant roots.'",
             "Q1. Which soil type is best for growing most crops because it holds both water and air?\nA) Pure sandy soil\nB) Loamy soil\nC) Pure clay soil\nD) Gravel\nAnswer: B - Loamy soil is rich in humus with balanced drainage.\n\nQ2. What does a wind vane measure?\nA) Rainfall amount\nB) Wind direction\nC) Air temperature\nD) Humidity\nAnswer: B - A wind vane points into the direction from which the wind blows."),
            ("Module 3: Simple Machines, Energy Forms & Safety Rules", "Levers, Pulleys, Inclined Planes, Forms of Energy & Road/Home Safety",
             "Simple machines reduce the effort needed to lift or move heavy loads. Energy exists as light, heat, sound, electrical, and mechanical energy.",
             "1. Identify everyday levers: seesaw, wheelbarrow, bottle opener, scissors.\n2. Follow electrical and road-crossing safety rules (Look Left, Right, Left).",
             "ARTICULATION DRILL: 'in-CLINED PLANE', 'me-CHAN-i-cal EN-er-gy', 'e-LEC-tri-cal SAFE-ty'.",
             "Q1. A wheelbarrow is an example of which simple machine?\nA) Pulley\nB) Lever\nC) Screw\nD) Wedge\nAnswer: B - A wheelbarrow is a second-class lever.\n\nQ2. Why should you never touch an electrical switch with wet hands?\nA) It cools the switch\nB) Water conducts electricity and can cause severe electric shock\nC) It saves power\nD) It cleans the wall\nAnswer: B - Water lowers skin resistance and conducts dangerous current."),
        ],
    },
    {
        "slug": "pri-digital-literacy-history-citizenship",
        "title": "Primary Digital Literacy, History & Citizenship Studies (Grades 1–6)",
        "grade_level": "Primary",
        "pillar": "Primary · Digital & Civic",
        "hours": 16,
        "desc": "NERDC Revised Primary Curriculum: Basic Digital Literacy, Nigerian & African History, Social & Citizenship Studies, and Cultural Arts.",
        "guidance": "Encourage pupils to identify computer parts hands-on and narrate local community history and civic values respectfully.",
        "modules": [
            ("Module 1: Basic Digital Literacy & Computer Parts", "Input, Processing, Output & Storage Devices, Safe Posture & Keyboard Skills",
             "A computer takes data through input devices (keyboard, mouse), processes it in the CPU, shows results on output devices (monitor, printer), and saves files in storage.",
             "1. Point to Monitor, Keyboard, Mouse, System Unit, and Printer.\n2. Sit upright with wrists level when typing.\n3. Shut down computers properly after class.",
             "ARTICULATION DRILL: 'IN-put de-VICE', 'PRO-cess-ing U-nit', 'OUT-put de-VICE'.",
             "Q1. Which device is used to type letters and numbers into a computer?\nA) Monitor\nB) Keyboard\nC) Printer\nD) Speaker\nAnswer: B - The keyboard is a primary text input device.\n\nQ2. Which component is called the 'brain' of the computer?\nA) Mouse\nB) Central Processing Unit (CPU)\nC) Scanner\nD) Flash drive\nAnswer: B - The CPU executes instructions and processes data."),
            ("Module 2: Nigerian & African History Heroes & Heritage", "Pre-Colonial Kingdoms, Independence Milestones & National Symbols",
             "Understanding national and African history builds identity, respect for heritage, and pride in peaceful community development.",
             "1. Identify national symbols: Flag, Coat of Arms, National Anthem, and Pledge.\n2. Discuss contributions of historic leaders, educators, and community builders.",
             "ARTICULATION DRILL: Recite the National Pledge clearly with steady pacing and proud posture.",
             "Q1. What do the two white horses on the Nigerian Coat of Arms represent?\nA) Agriculture\nB) Dignity\nC) Rivers\nD) Mountains\nAnswer: B - The two white horses symbolize dignity.\n\nQ2. What does the green color on the Nigerian flag represent?\nA) Peace\nB) Agriculture and natural wealth\nC) Rivers\nD) Sky\nAnswer: B - Green represents agriculture and fertile land."),
            ("Module 3: Social & Citizenship Studies, Honesty & Environmental Care", "Family & Community Roles, Rule Following, Honesty & Clean Environment",
             "Good citizens obey rules, respect elders and peers, tell the truth, and keep classrooms and neighborhoods clean.",
             "1. Practice peaceful conflict resolution using polite dialogue.\n2. Sort classroom waste and keep drainage channels free of litter.",
             "ARTICULATION DRILL: 're-SPON-si-ble CIT-i-zen-ship', 'co-op-er-A-tion', 'in-TEG-ri-ty'.",
             "Q1. Why is honesty important in a school community?\nA) It hides mistakes\nB) It builds trust between pupils, teachers, and parents\nC) It avoids homework\nD) It slows down class\nAnswer: B - Honesty creates mutual trust and fairness.\n\nQ2. Where should empty water sachets and paper wrappers be placed?\nA) In the gutter\nB) Inside a covered waste bin\nC) Under the desk\nD) On the playground\nAnswer: B - Proper bin disposal prevents flooding and disease."),
        ],
    },

    # ================= JUNIOR SECONDARY (JSS 1–3 / LOWER SECONDARY) =================
    {
        "slug": "jss-mathematics",
        "title": "JSS 1–3 Mathematics (BECE & Cambridge Lower Secondary)",
        "grade_level": "Junior_Secondary",
        "pillar": "JSS 1–3 · Core Subject",
        "hours": 20,
        "desc": "BECE & Lower Secondary Mathematics: Number Bases, Directed Numbers, Algebraic Expressions, Linear Equations, Geometry & Statistics.",
        "guidance": "Require students to show every step line-by-line rather than jumping straight to final answers.",
        "modules": [
            ("Module 1: Number Bases, Directed Numbers & Indices", "Binary (Base 2) Conversions, Negative Integer Operations & Laws of Indices",
             "Computers operate in Base 2 (0s and 1s). Directed numbers (+ and −) represent values above and below zero.",
             "1. Convert Base 10 to Base 2 by repeated division by 2, reading remainders upward.\n2. Remember: (−) × (−) = (+) and (+) × (−) = (−).\n3. Apply a^m × a^n = a^(m+n).",
             "ARTICULATION DRILL: 'BI-na-ry num-bers use base TWO; DEC-i-mal num-bers use base TEN.'",
             "Q1. Convert 13 (base 10) to base 2.\nA) 1011₂\nB) 1101₂\nC) 1110₂\nD) 1001₂\nAnswer: B - 8 + 4 + 0 + 1 = 13 → 1101₂.\n\nQ2. Simplify: (−6) × (−4) + (−10).\nA) −34\nB) +14\nC) −14\nD) +34\nAnswer: B - (−6)(−4) = +24; 24 − 10 = +14."),
            ("Module 2: Algebraic Expressions, Factorization & Linear Equations", "Collecting Like Terms, Expanding Brackets & Solving One-Variable Equations",
             "Algebra uses letters to represent unknown numbers. Whatever operation you perform on one side of an equation must be done to the other side.",
             "1. Group like terms: 5x + 3y − 2x + y = 3x + 4y.\n2. Expand brackets: 3(2x − 5) = 6x − 15.\n3. Isolate the unknown variable step by step.",
             "ARTICULATION DRILL: 'co-ef-FI-cient', 'al-ge-BRA-ic ex-PRES-sion', 'e-QUA-tion'.",
             "Q1. Solve for x: 4x − 7 = 17.\nA) x = 4\nB) x = 6\nC) x = 10\nD) x = 24\nAnswer: B - Add 7 to both sides (4x = 24), then divide by 4 (x = 6).\n\nQ2. Expand and simplify: 2(3a + 4) − a.\nA) 5a + 8\nB) 6a + 4\nC) 5a + 4\nD) 7a + 8\nAnswer: A - 6a + 8 − a = 5a + 8."),
            ("Module 3: Angles, Pythagoras Theorem & Mean/Median/Mode", "Angles on a Straight Line/Triangle, Right-Angled Triangles & Data Averages",
             "Angles on a straight line sum to 180°; interior angles of any triangle sum to 180°. In a right-angled triangle, a² + b² = c².",
             "1. Subtract known angles from 180° to find the missing angle.\n2. Use c = √(a² + b²) to find the hypotenuse.\n3. Arrange data in ascending order before finding the Median.",
             "ARTICULATION DRILL: 'hy-POT-e-nuse', 'py-THAG-o-ras THEO-rem', 'a-rith-MET-ic MEAN'.",
             "Q1. Two angles of a triangle are 65° and 45°. Find the third angle.\nA) 60°\nB) 70°\nC) 80°\nD) 90°\nAnswer: B - 180° − (65° + 45°) = 70°.\n\nQ2. A right-angled triangle has legs 6 cm and 8 cm. What is the hypotenuse?\nA) 14 cm\nB) 10 cm\nC) 12 cm\nD) 48 cm\nAnswer: B - √(6² + 8²) = √(36 + 64) = √100 = 10 cm."),
        ],
    },
    {
        "slug": "jss-english-literature",
        "title": "JSS 1–3 English Studies & Literature (BECE Core)",
        "grade_level": "Junior_Secondary",
        "pillar": "JSS 1–3 · Core Subject",
        "hours": 18,
        "desc": "BECE English & Literature: Active/Passive Voice, Direct/Indirect Speech, Letter Writing, Oral English & Prose/Drama/Poetry Genres.",
        "guidance": "Have students read dialogue aloud in pairs to master speech punctuation, intonation, and dramatic expression.",
        "modules": [
            ("Module 1: Active & Passive Voice and Direct/Indirect Speech", "Transforming Active Sentences to Passive & Shifting Tenses in Reported Speech",
             "In Active voice, the subject performs the action; in Passive voice, the receiver becomes the grammatical subject.",
             "1. Active: 'The prefect rang the bell.' → Passive: 'The bell was rung by the prefect.'\n2. In Indirect speech, shift present tense back to past tense and remove quotation marks.",
             "ARTICULATION DRILL: Pronounce past participles clearly: 'written', 'spoken', 'chosen', 'broken'.",
             "Q1. Change to passive voice: 'The teacher praised the students.'\nA) The students praise the teacher.\nB) The students were praised by the teacher.\nC) The students are praising the teacher.\nD) The teacher was praised.\nAnswer: B - Object 'the students' becomes the subject with past passive 'were praised'.\n\nQ2. Convert to indirect speech: Chidi said, 'I am ready.'\nA) Chidi said that I am ready.\nB) Chidi said that he was ready.\nC) Chidi says he is ready.\nD) Chidi said he will be ready.\nAnswer: B - Pronoun 'I' shifts to 'he' and 'am' shifts to 'was'."),
            ("Module 2: Formal vs. Informal Letter Writing & Essay Structure", "Addresses, Salutations, Paragraph Topic Sentences & Appropriate Closings",
             "Formal letters (to a Principal, Editor, or Official) require two addresses, a clear heading, and 'Yours faithfully'; informal letters use one address and a warm tone.",
             "1. Write the writer's address and date at the top right.\n2. For formal letters, add the recipient's title and address on the left.\n3. Close formal letters with 'Yours faithfully,' signature, and full name.",
             "ARTICULATION DRILL: 'sal-u-TA-tion', 'sub-SCRIP-tion', 'for-MAL-i-ty'.",
             "Q1. Which closing is standard for a formal letter beginning with 'Dear Sir,'?\nA) Yours lovingly,\nB) Yours faithfully,\nC) Best wishes,\nD) See you soon,\nAnswer: B - 'Dear Sir/Madam' pairs strictly with 'Yours faithfully,'.\n\nQ2. How many addresses appear on a formal letter?\nA) None\nB) One\nC) Two (Writer's address and Recipient's address)\nD) Three\nAnswer: C - Formal letters include both sender and recipient addresses."),
            ("Module 3: Literature Genres — Prose, Drama & Poetry Devices", "Simile, Metaphor, Personification, Plot, Setting & Characterization",
             "Literature expresses human experience through Prose (novels/short stories), Drama (plays acted on stage), and Poetry (verse with rhythm and imagery).",
             "1. Simile compares using 'like' or 'as'; Metaphor makes a direct comparison.\n2. Personification gives human qualities to non-human things.",
             "ARTICULATION DRILL: 'per-son-i-fi-CA-tion', 'char-ac-ter-i-ZA-tion', 'MET-a-phor'.",
             "Q1. Identify the figure of speech: 'The angry wind howled through the trees.'\nA) Simile\nB) Personification\nC) Hyperbole\nD) Pun\nAnswer: B - 'Angry' and 'howled' attribute human emotion/action to wind.\n\nQ2. Which literary genre is written primarily in dialogue and stage directions for performance?\nA) Prose\nB) Drama\nC) Biography\nD) Essay\nAnswer: B - Drama is structured for theatrical performance."),
        ],
    },
    {
        "slug": "jss-basic-science-lab",
        "title": "JSS 1–3 Basic / Intermediate Science & Lab Skills (BECE Core)",
        "grade_level": "Junior_Secondary",
        "pillar": "JSS 1–3 · STEM",
        "hours": 18,
        "desc": "BECE Basic Science: Elements/Compounds/Mixtures, Energy & Simple Circuits, Heat Transfer, Human Reproduction & Ecology.",
        "guidance": "Emphasize laboratory safety rules, proper instrument reading (meniscus/parallax), and hypothesis-driven observation.",
        "modules": [
            ("Module 1: Elements, Compounds, Mixtures & Separation Techniques", "Filtration, Evaporation, Distillation, Chromatography & Magnetic Separation",
             "Elements contain one type of atom; compounds chemically combine two or more elements; mixtures combine substances physically and can be separated by physical methods.",
             "1. Use filtration to separate insoluble sand from water.\n2. Use evaporation or distillation to recover dissolved salt from water.\n3. Use a magnet to separate iron filings from sulfur powder.",
             "ARTICULATION DRILL: 'dis-til-LA-tion', 'chro-ma-TOG-ra-phy', 'ho-mo-GE-neous'.",
             "Q1. Which method separates pure water from salt water while collecting the water?\nA) Filtration\nB) Simple Distillation\nC) Sieving\nD) Winnowing\nAnswer: B - Distillation boils the water and condenses the steam back into pure liquid.\n\nQ2. Air is classified as a mixture rather than a compound because:\nA) It is invisible\nB) Its gases retain their individual properties and vary in proportion\nC) It contains oxygen\nD) It has weight\nAnswer: B - Components of a mixture are not chemically bonded."),
            ("Module 2: Simple DC Electrical Circuits, Conductors & Magnetism", "Cells, Switches, Bulbs, Conductors vs. Insulators & Magnetic Poles",
             "Electric current flows only when there is a complete closed path from the positive terminal of a cell through the load back to the negative terminal.",
             "1. Trace the closed loop before closing the switch.\n2. Test materials (copper wire, plastic ruler, graphite pencil lead) for conductivity.\n3. Observe that like magnetic poles repel while unlike poles attract.",
             "ARTICULATION DRILL: 'con-DUC-tor', 'IN-su-la-tor', 'e-LEC-tri-cal CIR-cuit'.",
             "Q1. Why does a bulb fail to light when a switch in the circuit is open?\nA) The battery is too strong\nB) An open switch breaks the conducting path so current cannot flow\nC) The wires are copper\nD) Glass blocks light\nAnswer: B - Current requires an unbroken closed circuit.\n\nQ2. What happens when the North pole of one magnet is brought near the North pole of another?\nA) They attract strongly\nB) They repel each other\nC) Nothing happens\nD) They melt\nAnswer: B - Like magnetic poles repel."),
            ("Module 3: Heat Transfer, Measurement & Scientific Method", "Conduction, Convection, Radiation, SI Units & Preventing Parallax Error",
             "Heat moves from hotter to cooler regions via Conduction (solids), Convection (liquids/gases), and Radiation (empty space).",
             "1. Keep your eye level with the bottom of the liquid meniscus when reading a cylinder.\n2. Record measurements with exact SI units (kg, m, s, °C).",
             "ARTICULATION DRILL: 'con-DUC-tion', 'con-VEC-tion', 'ra-di-A-tion', 'PAR-al-lax ER-ror'.",
             "Q1. How does heat from the sun reach the Earth through space?\nA) Conduction\nB) Convection\nC) Radiation\nD) Evaporation\nAnswer: C - Radiation travels as electromagnetic waves without needing a medium.\n\nQ2. What is the standard SI unit of mass?\nA) Newton\nB) Kilogram (kg)\nC) Meter\nD) Liter\nAnswer: B - Kilogram (kg) is the SI base unit of mass."),
        ],
    },
    {
        "slug": "jss-digital-coding-logic",
        "title": "JSS 1–3 Digital Technologies & Computer Studies (BECE Core)",
        "grade_level": "Junior_Secondary",
        "pillar": "JSS 1–3 · Digital & ICT",
        "hours": 16,
        "desc": "NERDC & BECE Digital Technologies: Algorithms, Flowcharts, Spreadsheets (=SUM, =AVERAGE), Word Processing & Cyber Safety.",
        "guidance": "Have students write step-by-step algorithms on paper before testing formulas or logic blocks on a computer.",
        "modules": [
            ("Module 1: Algorithms, Flowcharts & Computational Thinking", "Step-by-Step Instructions, Start/Stop Ovals, Process Rectangles & Decision Diamonds",
             "An algorithm is a finite, unambiguous sequence of steps to solve a problem. Flowcharts visualize algorithms using standard symbols.",
             "1. Start every flowchart with a Start terminal oval.\n2. Use rectangles for processing steps and diamonds for Yes/No decisions.\n3. Test the algorithm with sample inputs.",
             "ARTICULATION DRILL: 'AL-go-rithm', 'FLOW-chart', 'de-CI-sion DI-a-mond'.",
             "Q1. Which flowchart symbol represents a Yes/No decision branch?\nA) Oval\nB) Rectangle\nC) Diamond\nD) Circle\nAnswer: C - A diamond represents conditional branching.\n\nQ2. Why must an algorithm be unambiguous?\nA) To look long\nB) So every step has one exact, clear meaning that a computer can execute reliably\nC) To avoid numbers\nD) Only for decoration\nAnswer: B - Computers execute literal instructions without guessing."),
            ("Module 2: Spreadsheets, Formulas & Class Score Analysis", "Rows, Columns, Cell References (B2) & =SUM / =AVERAGE Functions",
             "Spreadsheets organize data into rows (numbers) and columns (letters). Every formula starts with an equals sign (=).",
             "1. Enter subject scores in cells B2 through E2.\n2. Compute total with =SUM(B2:E2) and mean with =AVERAGE(B2:E2).",
             "ARTICULATION DRILL: 'Every spreadsheet FOR-mu-la begins with an E-quals sign.'",
             "Q1. Which character must start every spreadsheet formula?\nA) #\nB) =\nC) @\nD) *\nAnswer: B - Formulas always start with '='.\n\nQ2. What does =AVERAGE(C2:C11) return?\nA) The sum of C2 to C11\nB) The arithmetic mean of the 10 cells C2 through C11\nC) The largest value\nD) The smallest value\nAnswer: B - AVERAGE calculates the arithmetic mean."),
            ("Module 3: Cyber Hygiene, Strong Passwords & Phishing Defense", "Passphrases, Two-Factor Authentication (2FA) & Spotting Phishing Links",
             "Digital citizenship requires protecting personal and school accounts from credential theft and malware.",
             "1. Combine uppercase, lowercase, numbers, and symbols in passwords.\n2. Never share One-Time Passwords (OTPs) or click suspicious giveaway links.",
             "ARTICULATION DRILL: 'au-then-ti-CA-tion', 'PHISH-ing', 'cy-ber HY-giene'.",
             "Q1. What is phishing?\nA) Cleaning a monitor\nB) Deceptive messages or fake websites designed to steal passwords or money\nC) Installing a printer\nD) Saving a document\nAnswer: B - Phishing tricks users into disclosing sensitive credentials.\n\nQ2. Why is Two-Factor Authentication (2FA) effective?\nA) It deletes passwords\nB) Even if someone guesses your password, they cannot log in without your second verification factor\nC) It makes Wi-Fi faster\nD) It changes font size\nAnswer: B - 2FA adds a second independent verification layer."),
        ],
    },
    {
        "slug": "jss-business-studies",
        "title": "JSS 1–3 Business Studies (Bookkeeping, Commerce & Office Practice)",
        "grade_level": "Junior_Secondary",
        "pillar": "JSS 1–3 · Commercial Foundation",
        "hours": 16,
        "desc": "BECE Business Studies: Aids to Trade, Office Organization, Source Documents, Cash Book Entries & Consumer Protection.",
        "guidance": "Practice filling out sample receipts, invoices, and simple two-column cash books in class.",
        "modules": [
            ("Module 1: Commerce, Production & Aids to Trade", "Primary/Secondary/Tertiary Production, Banking, Transport, Insurance & Warehousing",
             "Commerce bridges the gap between producers and final consumers through trade and aids to trade (banking, transport, insurance, warehousing, communication).",
             "1. Classify local businesses into extractive, manufacturing, and service roles.\n2. Explain how insurance protects businesses against fire or transit loss.",
             "ARTICULATION DRILL: 'WARE-hous-ing', 'in-SUR-ance', 'dis-tri-BU-tion'.",
             "Q1. Which aid to trade stores seasonal goods safely until consumers need them?\nA) Banking\nB) Warehousing\nC) Advertising\nD) Mining\nAnswer: B - Warehousing provides safe storage and stabilizes supply.\n\nQ2. Farming and fishing belong to which stage of production?\nA) Primary (Extractive) production\nB) Secondary production\nC) Tertiary production\nD) Retail\nAnswer: A - Primary production extracts raw resources from nature."),
            ("Module 2: Source Documents & Simple Cash Book Bookkeeping", "Receipts, Invoices, Vouchers & Recording Cash Receipts vs. Payments",
             "Every bookkeeping entry begins with a verifiable source document. In a Cash Book, cash received is debited (left) and cash paid out is credited (right).",
             "1. Record receipts on the Debit side and payments on the Credit side.\n2. Balance the Cash Book by subtracting total payments from total receipts.",
             "ARTICULATION DRILL: 'DE-bit receipts on the left; CRE-dit payments on the right.'",
             "Q1. On which side of a Cash Book is money received recorded?\nA) Credit side (right)\nB) Debit side (left)\nC) Neither side\nD) Back cover\nAnswer: B - Cash inflows are debited in the Cash Book.\n\nQ2. Which source document confirms that cash has been received?\nA) Quotation\nB) Receipt\nC) Catalogue\nD) Order form\nAnswer: B - A receipt serves as proof of payment."),
            ("Module 3: Office Practice, Filing & Consumer Rights", "Alphabetical/Numerical Filing, Receptionist Etiquette & Consumer Protection",
             "Well-organized offices file documents systematically so records can be retrieved in seconds, while consumer protection laws guard buyers against fake goods.",
             "1. Arrange client folders strictly in alphabetical order by surname.\n2. Check expiry dates and regulatory approval numbers (e.g., NAFDAC) before buying.",
             "ARTICULATION DRILL: 'con-SU-mer pro-TEC-tion', 'al-pha-BET-i-cal FIL-ing'.",
             "Q1. Why do offices use systematic filing?\nA) To hide documents\nB) For safe keeping and rapid retrieval of records\nC) To waste folders\nD) To avoid computers\nAnswer: B - Organized filing ensures quick access and audit readiness.\n\nQ2. Which right entitles a buyer to accurate product labeling and expiry information?\nA) Right to be informed\nB) Right to overpay\nC) Right to litter\nD) Right to ignore safety\nAnswer: A - Consumers have the right to truthful product information."),
        ],
    },
    {
        "slug": "jss-social-citizenship-history",
        "title": "JSS 1–3 Social & Citizenship Studies, History & Civic Education",
        "grade_level": "Junior_Secondary",
        "pillar": "JSS 1–3 · Humanities & Civic",
        "hours": 16,
        "desc": "NERDC & BECE Social/Citizenship Studies & Nigerian History: Pre-Colonial Civilizations, Constitution, Fundamental Rights & Peacebuilding.",
        "guidance": "Use maps of Nigeria and West Africa to locate historic centers (Nok, Ife, Benin, Igbo-Ukwu, Kanem-Borno, Hausa States).",
        "modules": [
            ("Module 1: Early Nigerian & West African Civilizations", "Nok Terracotta, Igbo-Ukwu Bronze, Ife, Benin & Kanem-Borno Heritage",
             "Long before colonial rule, West African societies developed advanced metallurgy, governance, trade networks, and artistic traditions.",
             "1. Locate Nok, Igbo-Ukwu, Ife, Benin, and Kanem-Borno on a map.\n2. Compare their specialized crafts (iron smelting, lost-wax bronze casting, trans-Saharan trade).",
             "ARTICULATION DRILL: 'ar-chae-O-lo-gy', 'met-AL-lur-gy', 'civ-i-li-ZA-tion'.",
             "Q1. Igbo-Ukwu is famous in West African history for its ancient mastery of:\nA) Steam engines\nB) Intricate bronze and copper casting\nC) Plastic molding\nD) Aviation\nAnswer: B - Igbo-Ukwu artifacts showcase sophisticated 9th-century bronze metallurgy.\n\nQ2. Which ancient culture in central Nigeria is known for early iron smelting and terracotta sculptures?\nA) Nok culture\nB) Zulu kingdom\nC) Inca empire\nD) Roman empire\nAnswer: A - The Nok culture pioneered early ironworking and terracotta art."),
            ("Module 2: Constitution, Arms of Government & Rule of Law", "Legislature, Executive, Judiciary & Separation of Powers",
             "A constitution is the supreme law of a nation. Separating power among the Legislature (makes laws), Executive (implements laws), and Judiciary (interprets laws) prevents tyranny.",
             "1. Match each arm of government to its primary constitutional duty.\n2. Explain how checks and balances protect citizens.",
             "ARTICULATION DRILL: 'LEG-is-la-ture', 'ex-EC-u-tive', 'ju-DI-ci-a-ry'.",
             "Q1. Which arm of government interprets the law and settles constitutional disputes?\nA) Executive\nB) Legislature\nC) Judiciary\nD) Civil Service\nAnswer: C - Courts and judges form the Judiciary.\n\nQ2. Why are powers separated among three arms of government?\nA) To prevent abuse of power by any single individual or branch\nB) To stop laws from being made\nC) To eliminate elections\nD) To increase taxes\nAnswer: A - Separation of powers creates checks and balances."),
            ("Module 3: Fundamental Human Rights, National Unity & Peacebuilding", "Civic Duties, Respect for Diversity & Non-Violent Conflict Resolution",
             "Every citizen enjoys fundamental human rights paired with civic duties such as obeying laws, paying taxes, and respecting fellow citizens.",
             "1. List core rights (right to life, education, fair hearing, freedom of expression).\n2. Practice mediation steps to settle disagreements peacefully.",
             "ARTICULATION DRILL: 'fun-da-MEN-tal HU-man RIGHTS', 'me-di-A-tion'.",
             "Q1. Which civic duty supports public schools, roads, and hospitals?\nA) Tax evasion\nB) Honest payment of taxes and protection of public property\nC) Vandalism\nD) Election boycott\nAnswer: B - Taxes and civic stewardship fund public infrastructure.\n\nQ2. What is the healthiest first step when two groups disagree?\nA) Violence\nB) Calm dialogue and neutral mediation\nC) Spreading rumors\nD) Destroying property\nAnswer: B - Structured dialogue resolves disputes constructively."),
        ],
    },
    {
        "slug": "jss-agricultural-science",
        "title": "JSS 1–3 Agricultural Science & Pre-Vocational Studies (BECE)",
        "grade_level": "Junior_Secondary",
        "pillar": "JSS 1–3 · Agriculture & Food",
        "hours": 16,
        "desc": "BECE Agricultural Science: Crop Classification, Farm Tools & Maintenance, Soil Fertility, Livestock Management & Post-Harvest Storage.",
        "guidance": "Inspect school garden beds and demonstrate proper cleaning and oiling of cutlasses, hoes, and watering cans.",
        "modules": [
            ("Module 1: Classification of Crops & Simple Farm Tools", "Cereals, Legumes, Tubers, Cash Crops & Care of Cutlass, Hoe, Rake and Spade",
             "Crops are classified by life cycle (annual, biennial, perennial) and use (cereals like maize, legumes like cowpea, root/tubers like yam and cassava).",
             "1. Group local crops into cereals, legumes, tubers, and tree crops.\n2. Clean soil off metal tools after use and oil blades to prevent rust.",
             "ARTICULATION DRILL: 'le-GU-mi-nous crops fix NI-tro-gen in the soil.'",
             "Q1. Which crop belongs to the legume family and enriches soil nitrogen?\nA) Yam\nB) Cowpea (Beans)\nC) Cassava\nD) Maize\nAnswer: B - Legumes host nitrogen-fixing bacteria in root nodules.\n\nQ2. Why should metal farm tools be washed, dried, and oiled before storage?\nA) To make them heavier\nB) To prevent rusting and prolong tool lifespan\nC) To dull the blade\nD) To change color\nAnswer: B - Oil blocks moisture and oxygen from corroding iron/steel."),
            ("Module 2: Soil Conservation, Composting & Organic Manure", "Mulching, Crop Rotation, Compost Preparation & Preventing Erosion",
             "Continuous farming depletes soil nutrients. Crop rotation, mulching, and organic compost restore fertility naturally.",
             "1. Layer dry leaves, green weeds, and animal manure to build a compost heap.\n2. Rotate deep-rooted tubers with shallow-rooted cereals and legumes.",
             "ARTICULATION DRILL: 'crop ro-TA-tion', 'or-GAN-ic COM-post', 'e-RO-sion con-TROL'.",
             "Q1. How does mulching protect topsoil during hot dry spells?\nA) By drying the roots\nB) By covering the soil surface to reduce evaporation and suppress weeds\nC) By removing humus\nD) By compacting clay\nAnswer: B - Mulch conserves soil moisture and regulates temperature.\n\nQ2. Why do farmers practice crop rotation?\nA) To confuse pests and prevent depletion of specific soil nutrients\nB) To avoid harvesting\nC) To use more land\nD) To stop rain\nAnswer: A - Rotating crop families breaks pest cycles and balances soil fertility."),
            ("Module 3: Poultry & Small Livestock Husbandry and Storage", "Brooding, Balanced Feed, Hygiene & Silo/Hermetic Grain Storage",
             "Healthy livestock require clean housing, clean water, balanced rations, and timely vaccination. Post-harvest storage prevents weevil damage.",
             "1. Check poultry feeders, drinkers, and dry litter hygiene.\n2. Store dried grains in airtight bags or silos to prevent moisture and pests.",
             "ARTICULATION DRILL: 'her-MET-ic STOR-age', 'bal-ANCED RA-tion', 'bi-o-se-CU-ri-ty'.",
             "Q1. Why must harvested maize be thoroughly dried before storage?\nA) To make it heavier\nB) High moisture encourages mold growth and aflatoxin spoilage\nC) To turn it green\nD) To attract weevils\nAnswer: B - Low moisture content prevents fungal spoilage.\n\nQ2. What is biosecurity on a poultry farm?\nA) Playing music for birds\nB) Hygiene and access-control measures that keep infectious diseases out of the flock\nC) Feeding only grass\nD) Painting cages\nAnswer: B - Biosecurity prevents disease introduction and spread."),
        ],
    },

    # ================= SENIOR SECONDARY — COMPULSORY CORE (ALL ARMS) =================
    {
        "slug": "sss-english-language-core",
        "title": "SS 1–3 English Language (WAEC / NECO / IGCSE Compulsory Core)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Compulsory Core",
        "hours": 24,
        "desc": "WAEC/NECO Paper 1, 2 & 3 Mastery: Essay & Letter Writing, Comprehension, Summary Writing, Lexis & Structure, and Oral English (Phonetics & Stress).",
        "guidance": "Practice timed WAEC summary extraction (writing crisp, single-sentence answers without lifting whole paragraphs) and Oral English stress drills.",
        "modules": [
            ("Module 1: WAEC/NECO Summary & Reading Comprehension Mastery", "Extracting Topic Sentences, Eliminating Examples/Illustrations & Context Vocabulary",
             "In WAEC Summary, examiners award marks for concise, grammatically complete sentences that state core points in your own words without preamble or illustrations.",
             "1. Read summary questions before reading the passage.\n2. Strip away adjectives, examples ('such as...'), and repetitions.\n3. Write each answer in one clear, complete sentence.",
             "ARTICULATION DRILL: State a 40-word paragraph idea in one crisp 12-word sentence aloud.",
             "Q1. What causes candidates to lose half their marks in WAEC Summary answers?\nA) Writing complete sentences\nB) Copying verbatim chunks with unnecessary examples and grammatical errors\nC) Answering every question\nD) Using clear handwriting\nAnswer: B - Verbatim lifting and incomplete phrases incur heavy penalties.\n\nQ2. How should you determine the meaning of an underlined word in Comprehension?\nA) Guess blindly\nB) Analyze the surrounding sentence context and replace it with a fitting synonym of the same word class\nC) Pick the longest option\nD) Ignore the sentence\nAnswer: B - Context clues and matching part of speech confirm the exact meaning."),
            ("Module 2: Essay Writing, Concord & Lexis and Structure", "Argumentative, Expository & Formal Essays, Subject-Verb Concord & Idioms",
             "High-scoring WAEC essays demonstrate clear organization (Introduction, 3–4 Body Paragraphs, Conclusion), accurate subject-verb concord, and varied sentence structure.",
             "1. Apply concord rules: 'Neither the principal nor the teachers WERE...' (proximity rule).\n2. Distinguish easily confused pairs: stationary/stationery, principal/principle, affect/effect.",
             "ARTICULATION DRILL: 'The PRIN-ci-pal upheld high MOR-al PRIN-ci-ples.'",
             "Q1. Choose the verb that agrees with the subject: 'Each of the candidates ___ required to bring a calculator.'\nA) are\nB) were\nC) is\nD) have been\nAnswer: C - 'Each' is singular and takes the singular verb 'is'.\n\nQ2. Select the right word: 'The vehicle remained ___ at the traffic light.'\nA) stationery\nB) stationary\nC) statuary\nD) sanitary\nAnswer: B - 'Stationary' means not moving; 'stationery' refers to writing materials."),
            ("Module 3: Oral English — Vowel/Consonant Contrasts, Stress & Emphatic Stress", "Phonetic Symbols, Word Stress Rules (-tion, -ic, -ity) & Emphatic Stress Questions",
             "WAEC Paper 3 (Oral English) tests vowel/consonant recognition, primary syllable stress, rhyme, and emphatic stress.",
             "1. Words ending in -tion, -sion, -ic, and -ity carry primary stress on the penultimate (second-to-last) syllable: e.g., de-MOC-ra-cy, e-co-NOM-ic.\n2. In Emphatic Stress, the correct question challenges the CAPITALIZED stressed word.",
             "ARTICULATION DRILL: 'de-MOC-ra-cy', 'e-co-NOM-ic', 'en-vi-ron-MEN-tal', 'pho-TOG-ra-phy'.",
             "Q1. Which syllable carries primary stress in 'e-co-NOM-ic'?\nA) E-\nB) -co-\nC) -NOM-\nD) -ic\nAnswer: C - Words ending in '-ic' take stress on the syllable immediately before '-ic'.\n\nQ2. Choose the question that prompts this emphatic response: 'JOHN stole the blue bag.'\nA) Did John steal the red bag?\nB) Did Peter steal the blue bag?\nC) Did John buy the blue bag?\nD) Did John steal the blue box?\nAnswer: B - Challenging 'Peter' forces contrastive stress onto 'JOHN'."),
        ],
    },
    {
        "slug": "sss-general-mathematics-core",
        "title": "SS 1–3 General Mathematics (WAEC / NECO / IGCSE Compulsory Core)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Compulsory Core",
        "hours": 28,
        "desc": "WAEC/NECO Core & Extended Mathematics: Indices & Logarithms, Quadratic Equations, Trigonometry, Circle Theorems, Mensuration & Statistics.",
        "guidance": "Train students to verify quadratic roots, label circle theorem reasons explicitly, and maintain 4-significant-figure accuracy.",
        "modules": [
            ("Module 1: Indices, Logarithms & Quadratic Equations", "Laws of Logarithms, Factorization, Completing the Square & Quadratic Formula",
             "Logarithms transform multiplication into addition: log(ab) = log a + log b. Quadratic equations (ax² + bx + c = 0) yield up to two real roots.",
             "1. Apply x = [−b ± √(b² − 4ac)] / 2a when factorization is not obvious.\n2. Check roots by substituting back into the original equation.",
             "ARTICULATION DRILL: 'dis-CRIM-i-nant', 'qua-DRAT-ic FOR-mu-la', 'LOG-a-rithm'.",
             "Q1. Solve x² − 5x + 6 = 0.\nA) x = 1 or 6\nB) x = 2 or 3\nC) x = −2 or −3\nD) x = 5 or 6\nAnswer: B - (x − 2)(x − 3) = 0 gives x = 2 or x = 3.\n\nQ2. Evaluate log₁₀(1000) + log₁₀(10).\nA) 3\nB) 4\nC) 10\nD) 30\nAnswer: B - 3 + 1 = 4."),
            ("Module 2: Trigonometry (SOHCAHTOA, Sine & Cosine Rules) & Bearings", "Right-Angled Trig Ratios, Angles of Elevation/Depression & Three-Figure Bearings",
             "Trigonometry links side ratios to angles in triangles. Bearings are always measured clockwise from True North using three digits (e.g., 045°).",
             "1. Use Sine Rule (a/sin A = b/sin B) when given two angles and a side.\n2. Use Cosine Rule (a² = b² + c² − 2bc cos A) when given two sides and the included angle.",
             "ARTICULATION DRILL: 'trig-o-NOM-e-try', 'el-e-VA-tion', 'three-FIG-ure BEAR-ing'.",
             "Q1. In a right-angled triangle, the opposite side to angle θ is 5 cm and the hypotenuse is 10 cm. Find θ.\nA) 30°\nB) 45°\nC) 60°\nD) 90°\nAnswer: A - sin θ = 5/10 = 0.5, so θ = 30°.\n\nQ2. What is the three-figure bearing of South-West?\nA) 045°\nB) 135°\nC) 225°\nD) 315°\nAnswer: C - South is 180° plus 45° west = 225°."),
            ("Module 3: Circle Theorems, Mensuration & Cumulative Frequency (Ogive)", "Angle at Center = 2 × Angle at Circumference, Cyclic Quadrilaterals, Cylinders/Cones & Quartiles",
             "Circle theorems allow exact deduction of unknown angles without protractors. Ogive curves determine Median (Q2) and Interquartile Range (Q3 − Q1).",
             "1. Opposite angles of a cyclic quadrilateral sum to 180°.\n2. Volume of a cylinder = πr²h; Volume of a cone = (1/3)πr²h.",
             "ARTICULATION DRILL: 'CY-clic quad-ri-LAT-er-al', 'in-ter-QUAR-tile RANGE'.",
             "Q1. The angle subtended by an arc at the center of a circle is 110°. What is the angle subtended at the circumference?\nA) 220°\nB) 55°\nC) 70°\nD) 110°\nAnswer: B - Angle at the center is twice the angle at the circumference (110° ÷ 2 = 55°).\n\nQ2. Opposite angles of a cyclic quadrilateral add up to:\nA) 90°\nB) 180°\nC) 270°\nD) 360°\nAnswer: B - Opposite angles of a cyclic quadrilateral are supplementary (180°)."),
        ],
    },
    {
        "slug": "sss-civic-heritage-core",
        "title": "SS 1–3 Civic Education, Citizenship & Heritage Studies (Core)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Compulsory Core",
        "hours": 16,
        "desc": "NERDC & WAEC Civic Education / Citizenship & Heritage: Values, Democracy, Rule of Law, Human Trafficking Prevention & National Integration.",
        "guidance": "Connect constitutional articles and civic responsibilities to real community leadership and youth integrity.",
        "modules": [
            ("Module 1: Core Values, Self-Reliance & Youth Empowerment", "Integrity, Contentment, Discipline & Entrepreneurial Self-Reliance",
             "Sustainable national development rests on citizens practicing integrity, accountability, and productive skill mastery.",
             "1. Contrast positive civic values against corruption and examination malpractice.\n2. Outline how vocational and digital skills foster youth self-reliance.",
             "ARTICULATION DRILL: 'in-TEG-ri-ty', 'ac-count-a-BIL-i-ty', 'self-re-LI-ance'.",
             "Q1. Which value describes doing the right thing even when nobody is watching?\nA) Nepotism\nB) Integrity\nC) Apathy\nD) Extortion\nAnswer: B - Integrity is consistent moral uprightness.\n\nQ2. How does youth skill acquisition reduce crime?\nA) By discouraging education\nB) By creating legitimate income pathways and productive employment\nC) By closing schools\nD) By avoiding teamwork\nAnswer: B - Productive skills empower youth economically."),
            ("Module 2: Pillars of Democracy, Electoral Integrity & Rule of Law", "Free & Fair Elections, Independent Judiciary, Press Freedom & Constitutionalism",
             "Democracy thrives when elections are transparent, courts are independent, and leaders obey constitutional limits.",
             "1. Explain the roles of an independent electoral commission and civil society observers.\n2. Identify constitutional safeguards against arbitrary detention.",
             "ARTICULATION DRILL: 'con-sti-TU-tion-al-ism', 'e-LEC-to-ral in-TEG-ri-ty'.",
             "Q1. What makes an election credible in a democracy?\nA) Voter intimidation\nB) Transparent voting, accurate counting, and respect for the rule of law\nC) Ballot snatching\nD) Secret results\nAnswer: B - Credibility depends on transparency and impartial rules.\n\nQ2. What does 'supremacy of the constitution' mean?\nA) Politicians can ignore laws\nB) The constitution is the highest authority binding both leaders and citizens\nC) Courts have no power\nD) Only local bylaws matter\nAnswer: B - Every government action must conform to the constitution."),
            ("Module 3: Public Health, Drug Abuse Prevention & Human Rights Protection", "Dangers of Substance Abuse, Combating Human Trafficking & Civic Advocacy",
             "Protecting young people from substance abuse and human trafficking preserves human dignity and community safety.",
             "1. Identify warning signs and legal consequences of illicit drug trafficking/abuse.\n2. Know official reporting channels for human rights abuses.",
             "ARTICULATION DRILL: 're-ha-bil-i-TA-tion', 'ad-VO-ca-cy', 'hu-man DIG-ni-ty'.",
             "Q1. Which agency in Nigeria leads the fight against illicit drug trafficking and abuse?\nA) WAEC\nB) NDLEA\nC) NIPOST\nD) JAMB\nAnswer: B - The National Drug Law Enforcement Agency (NDLEA) enforces drug laws.\n\nQ2. Which factor helps protect youth against human trafficking scams?\nA) Accepting unverified foreign job offers blindly\nB) Verifying travel/employment offers through official channels and family/school guidance\nC) Handing over passports to strangers\nD) Leaving school early\nAnswer: B - Verification exposes fraudulent recruitment schemes."),
        ],
    },
    {
        "slug": "sss-digital-technologies-ict",
        "title": "SS 1–3 Digital Technologies & Data Processing (WAEC / IGCSE Core)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Compulsory Core",
        "hours": 18,
        "desc": "NERDC Digital Technologies & WAEC Data Processing / Computer Studies: Relational Databases, Networking, Logic Gates, Web Basics & AI Literacy.",
        "guidance": "Practice truth tables for AND/OR/NOT gates and design simple normalized student-record tables.",
        "modules": [
            ("Module 1: Number Systems, Boolean Logic Gates & Truth Tables", "Binary/Hexadecimal Conversions & AND, OR, NOT, NAND, NOR Logic Gates",
             "Digital processors execute logic using electronic gates that evaluate binary 0 (LOW) and 1 (HIGH) inputs.",
             "1. Construct truth tables for AND (output 1 only if both inputs are 1) and OR.\n2. Convert 4-bit binary nibbles directly into Hexadecimal digits (0–F).",
             "ARTICULATION DRILL: 'hex-a-DEC-i-mal', 'BOOL-e-an AL-ge-bra', 'TRUTH ta-ble'.",
             "Q1. What is the output of a 2-input AND gate when Input A = 1 and Input B = 0?\nA) 1\nB) 0\nC) 2\nD) Undefined\nAnswer: B - An AND gate outputs 1 only when ALL inputs are 1.\n\nQ2. What is the binary value 1111₂ in Hexadecimal?\nA) 9\nB) A\nC) E\nD) F\nAnswer: D - 1111₂ = 15₁₀ = F in Hexadecimal."),
            ("Module 2: Relational Databases, Primary Keys & SQL Queries", "Tables, Records, Fields, Primary/Foreign Keys & SELECT/WHERE Queries",
             "Relational databases eliminate data duplication by linking structured tables through unique Primary Keys.",
             "1. Design a Students table with StudentID (Primary Key), FullName, and ClassArm.\n2. Write SELECT FullName FROM Students WHERE ClassArm = 'Science'.",
             "ARTICULATION DRILL: 're-LA-tion-al DA-ta-base', 'PRI-ma-ry KEY', 'nor-mal-i-ZA-tion'.",
             "Q1. Which database constraint uniquely identifies every record in a table?\nA) Foreign Key\nB) Primary Key\nC) Default Value\nD) Comment\nAnswer: B - A Primary Key must be unique and non-null for every row.\n\nQ2. Which SQL keyword filters rows that meet a specific condition?\nA) SORT\nB) WHERE\nC) ADD\nD) PRINT\nAnswer: B - The WHERE clause filters records matching specified criteria."),
            ("Module 3: Computer Networks, Cloud Systems & Responsible AI", "LAN/WAN, IP Addressing, Routers, Cloud Backup & Verifying AI Outputs",
             "Networks connect devices via protocols (TCP/IP, HTTP/HTTPS) to share data securely across classrooms and global cloud servers.",
             "1. Distinguish LAN (school campus) from WAN (the global Internet).\n2. Verify AI-generated summaries against primary textbooks.",
             "ARTICULATION DRILL: 'PRO-to-col', 'en-CRYP-tion', 'BAND-width'.",
             "Q1. What does HTTPS provide that plain HTTP does not?\nA) Larger fonts\nB) Encrypted communication protecting passwords and data in transit\nC) Offline printing\nD) Free electricity\nAnswer: B - HTTPS uses TLS encryption to secure web traffic.\n\nQ2. Which network device forwards data packets between a school LAN and the Internet?\nA) Printer\nB) Router\nC) Scanner\nD) Projector\nAnswer: B - A router routes packets across distinct networks."),
        ],
    },

    # ================= SENIOR SECONDARY — SCIENCE ARM =================
    {
        "slug": "sss-science-biology",
        "title": "SS 1–3 Biology (WAEC / NECO / Cambridge IGCSE Science Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Science Arm",
        "hours": 26,
        "desc": "Complete WAEC/NECO & IGCSE Biology: Cell Structure & Osmosis, Nutrition & Transport Systems, Genetics & Heredity, Ecology & Practical Specimens.",
        "guidance": "Require neat, unshaded biological drawings with ruled horizontal label lines and magnification calculations (Magnification = Drawing Size / Actual Size).",
        "modules": [
            ("Module 1: Cell Biology, Diffusion, Osmosis & Enzyme Action", "Plant vs. Animal Cells, Organelles, Osmosis in Living Tissues & Enzyme Specificity",
             "The cell is the structural and functional unit of life. Water moves across selectively permeable membranes from higher water potential to lower water potential (osmosis).",
             "1. Compare plant cells (cell wall, chloroplasts, large vacuole) with animal cells.\n2. Predict plasmolysis when plant tissue is placed in concentrated salt/sugar solution.\n3. Explain how temperature and pH affect enzyme active sites.",
             "ARTICULATION DRILL: 'mi-to-CHON-dri-a', 'plas-MOL-y-sis', 'se-LEC-tive-ly PER-me-a-ble'.",
             "Q1. Which organelle is the site of aerobic respiration and ATP energy release?\nA) Ribosome\nB) Mitochondrion\nC) Cell wall\nD) Vacuole\nAnswer: B - Mitochondria generate cellular energy (ATP).\n\nQ2. What happens to a red blood cell placed in distilled (pure) water?\nA) It shrinks (crenates)\nB) Water enters by osmosis until the cell swells and bursts (hemolysis)\nC) Nothing happens\nD) It forms a cell wall\nAnswer: B - Without a rigid cell wall, animal cells burst in hypotonic solutions."),
            ("Module 2: Transport in Plants & Humans, Respiration & Excretion", "Xylem & Phloem, Mammalian Heart & Double Circulation, Nephron Ultrafiltration",
             "Xylem transports water and mineral ions upward; Phloem translocates manufactured sugars. Mammals use double circulation to maintain high oxygenated blood pressure.",
             "1. Trace blood flow: Vena Cava → Right Atrium → Right Ventricle → Pulmonary Artery → Lungs → Pulmonary Vein → Left Atrium → Left Ventricle → Aorta.\n2. Distinguish excretion (removal of metabolic waste like urea) from egestion.",
             "ARTICULATION DRILL: 'trans-lo-CA-tion', 'ul-tra-fil-TRA-tion', 'home-o-STA-sis'.",
             "Q1. Which chamber of the mammalian heart has the thickest muscular wall?\nA) Right atrium\nB) Left atrium\nC) Right ventricle\nD) Left ventricle\nAnswer: D - The left ventricle pumps blood at high pressure to the entire body.\n\nQ2. Which vascular tissue transports sucrose and amino acids from leaves to roots?\nA) Xylem\nB) Phloem\nC) Epidermis\nD) Cambium\nAnswer: B - Phloem carries out translocation of organic nutrients."),
            ("Module 3: Mendelian Genetics, Ecology & WAEC Biology Practicals", "Monohybrid Crosses (3:1 Ratio), Food Webs, Nutrient Cycles & Specimen Drawings",
             "Genes occupy loci on chromosomes. Crossing two heterozygous parents (Tt × Tt) yields a 3:1 dominant-to-recessive phenotypic ratio.",
             "1. Draw a complete Punnett square showing Parental Genotypes, Gametes, F1 Genotypes, and Phenotypes.\n2. Calculate Magnification = Image Length ÷ Specimen Length.",
             "ARTICULATION DRILL: 'het-er-o-ZY-gous', 'PHE-no-type', 'GEN-o-type', 'bi-o-di-VER-si-ty'.",
             "Q1. In pea plants, tall (T) is dominant over dwarf (t). What percentage of offspring from Tt × Tt will be dwarf?\nA) 0%\nB) 25%\nC) 50%\nD) 75%\nAnswer: B - Genotypes are 1 TT : 2 Tt : 1 tt; only tt (1/4 = 25%) is dwarf.\n\nQ2. A leaf specimen is 4 cm long and a student's drawing is 10 cm long. What is the magnification?\nA) ×0.4\nB) ×2.5\nC) ×6.0\nD) ×40\nAnswer: B - Magnification = 10 cm ÷ 4 cm = ×2.5."),
        ],
    },
    {
        "slug": "sss-science-chemistry",
        "title": "SS 1–3 Chemistry (WAEC / NECO / Cambridge IGCSE Science Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Science Arm",
        "hours": 26,
        "desc": "Complete WAEC/NECO & IGCSE Chemistry: Atomic Structure & Periodic Table, Stoichiometry & Mole Concept, Acids/Bases/Salts, Electrochemistry, Organic Chemistry & Volumetric/Qualitative Practicals.",
        "guidance": "Enforce balanced chemical equations with state symbols and 2-decimal-place burette readings in titration practicals.",
        "modules": [
            ("Module 1: Atomic Structure, Chemical Bonding & Stoichiometry (Mole Concept)", "Electron Configuration, Ionic vs. Covalent Bonding & Molar Mass / Gas Volume Calculations",
             "Atoms bond by transferring electrons (ionic) or sharing electron pairs (covalent) to achieve stable noble-gas configurations. One mole of any gas occupies 22.4 dm³ at STP.",
             "1. Write electron configurations up to Calcium (Z=20).\n2. Balance equations before calculating reacting masses or molar volumes.\n3. Use n = mass / Molar Mass and n = C × V(dm³).",
             "ARTICULATION DRILL: 'stoi-chi-OM-e-try', 'e-lec-tro-neg-a-TIV-i-ty', 'co-VA-lent BOND'.",
             "Q1. How many moles are contained in 11 g of CO₂ (C = 12, O = 16)?\nA) 0.25 mol\nB) 0.50 mol\nC) 1.00 mol\nD) 4.00 mol\nAnswer: A - Molar mass of CO₂ = 12 + 32 = 44 g/mol; 11 ÷ 44 = 0.25 mol.\n\nQ2. Which type of bond is formed between Sodium (Na) and Chlorine (Cl) in NaCl?\nA) Covalent bond\nB) Ionic (electrovalent) bond\nC) Metallic bond\nD) Hydrogen bond\nAnswer: B - Sodium transfers one valence electron to Chlorine."),
            ("Module 2: Acids, Bases, Salts, Redox & Electrolysis", "pH Scale, Salt Preparation, Oxidation Numbers & Faraday's Laws of Electrolysis",
             "Acids donate protons (H⁺); bases accept protons. In Redox reactions, oxidation is loss of electrons (OIL) and reduction is gain of electrons (RIG).",
             "1. Choose titration for soluble salts (Na, K, NH₄) and precipitation for insoluble salts (BaSO₄, AgCl).\n2. Assign oxidation states to identify oxidizing and reducing agents.",
             "ARTICULATION DRILL: 'neu-tral-i-ZA-tion', 'e-lec-TROL-y-sis', 'OX-i-diz-ing A-gent'.",
             "Q1. Which gas is liberated when dilute HCl reacts with zinc metal?\nA) Oxygen\nB) Hydrogen\nC) Chlorine\nD) Carbon(IV) oxide\nAnswer: B - Zn + 2HCl → ZnCl₂ + H₂(g).\n\nQ2. In the reaction CuO + H₂ → Cu + H₂O, which substance is reduced?\nA) H₂\nB) CuO\nC) H₂O\nD) None\nAnswer: B - CuO loses oxygen (Cu²⁺ gains 2e⁻ to become Cu)."),
            ("Module 3: Organic Chemistry & WAEC Titration / Salt Analysis Practicals", "Alkanes, Alkenes, Alkanols, Alkanoic Acids, Titration Formula (CaVa/CbVb) & Cation/Anion Tests",
             "Organic compounds are grouped into homologous series sharing a general formula and functional group. Acid-base titrations determine unknown concentrations.",
             "1. Apply (Ca × Va) / (Cb × Vb) = na / nb.\n2. Identify cations (Cu²⁺ blue precipitate with NaOH; Fe²⁺ dirty green; Fe³⁺ reddish-brown) and anions (CO₃²⁻ effervescence turning limewater milky).",
             "ARTICULATION DRILL: 'ho-MOL-o-gous SE-ries', 'ef-fer-VES-cence', 'pre-CIP-i-tate'.",
             "Q1. What observation confirms Carbon(IV) oxide (CO₂) gas in qualitative analysis?\nA) Relights a glowing splint\nB) Turns limewater (Ca(OH)₂) milky\nC) Pops with a lighted splint\nD) Bleaches litmus paper\nAnswer: B - CO₂ forms insoluble white CaCO₃ in limewater.\n\nQ2. Which functional group characterizes alkanols (alcohols)?\nA) -COOH\nB) -OH (hydroxyl group)\nC) -CHO\nD) C=C\nAnswer: B - Alkanols contain the -OH hydroxyl functional group."),
        ],
    },
    {
        "slug": "sss-science-physics",
        "title": "SS 1–3 Physics (WAEC / NECO / Cambridge IGCSE Science Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Science Arm",
        "hours": 26,
        "desc": "Complete WAEC/NECO & IGCSE Physics: Mechanics & Motion, Waves & Optics, Electricity & Magnetism, Nuclear Physics & Practical Oscillations/Circuits.",
        "guidance": "Require Free-Body Diagrams, explicit SI unit conversions before substitution, and slope calculations with large triangles on graphs.",
        "modules": [
            ("Module 1: Scalars/Vectors, Equations of Motion & Newton's Laws", "v = u + at, s = ut + ½at², Projectile Motion, Momentum & Work-Energy-Power",
             "Kinematics describes uniformly accelerated motion, while Newton's Second Law (F = ma) links net force to acceleration and momentum change.",
             "1. Resolve vectors into perpendicular horizontal (F cos θ) and vertical (F sin θ) components.\n2. Conserve total linear momentum in collisions: m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂.",
             "ARTICULATION DRILL: 'ac-cel-er-A-tion', 'con-ser-VA-tion of mo-MEN-tum', 'pro-JEC-tile'.",
             "Q1. A car accelerates uniformly from rest to 20 m/s in 5 seconds. Calculate its acceleration.\nA) 100 m/s²\nB) 4 m/s²\nC) 15 m/s²\nD) 25 m/s²\nAnswer: B - a = (v − u) / t = (20 − 0) / 5 = 4 m/s².\n\nQ2. Which physical quantity is a vector?\nA) Mass\nB) Temperature\nC) Velocity\nD) Energy\nAnswer: C - Velocity has both magnitude and direction."),
            ("Module 2: Waves, Sound, Reflection, Refraction & Lenses", "v = fλ, Snell's Law (n = sin i / sin r), Total Internal Reflection & Lens Formula",
             "Waves transfer energy without permanent transfer of matter. Light obeys reflection and refraction laws across plane/curved mirrors and lenses.",
             "1. Apply v = fλ for all mechanical and electromagnetic waves.\n2. Use 1/f = 1/u + 1/v with the Real-is-Positive sign convention.",
             "ARTICULATION DRILL: 're-FRAC-tion', 'to-tal in-TER-nal re-FLEC-tion', 'WAVE-length'.",
             "Q1. A wave has a frequency of 50 Hz and a wavelength of 0.4 m. What is its speed?\nA) 125 m/s\nB) 20 m/s\nC) 50.4 m/s\nD) 0.008 m/s\nAnswer: B - v = fλ = 50 × 0.4 = 20 m/s.\n\nQ2. Total internal reflection occurs only when light travels from:\nA) Air into glass\nB) An optically denser medium toward a less dense medium at an angle greater than the critical angle\nC) Vacuum into water\nD) Any angle in air\nAnswer: B - Both density direction and i > c are required."),
            ("Module 3: Current Electricity, Electromagnetism, Solar PV & WAEC Practicals", "Ohm's Law (V = IR), Series/Parallel Circuits, Transformers & Pendulum/Circuit Practicals",
             "Electrical power P = IV = I²R. Step-up and step-down transformers adjust AC voltage via Np/Ns = Vp/Vs.",
             "1. Wire ammeters in series and voltmeters in parallel.\n2. Plot graphs covering at least 75% of the grid and compute slope Δy / Δx.",
             "ARTICULATION DRILL: 'e-lec-tro-mag-NET-ic in-DUC-tion', 're-sis-TIV-i-ty'.",
             "Q1. A 12 V battery drives a current of 3 A through a resistor. What is the resistance?\nA) 36 Ω\nB) 4 Ω\nC) 9 Ω\nD) 15 Ω\nAnswer: B - R = V / I = 12 V / 3 A = 4 Ω.\n\nQ2. Why is electrical power transmitted over long distances at very high voltage?\nA) To melt cables\nB) To reduce current (I = P/V) and minimize I²R heat loss in transmission lines\nC) To increase resistance\nD) For DC motors only\nAnswer: B - Lower current drastically cuts I²R resistive power loss."),
        ],
    },
    {
        "slug": "sss-science-further-maths",
        "title": "SS 1–3 Further Mathematics (WAEC / NECO / IGCSE Additional Maths)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Science Arm",
        "hours": 24,
        "desc": "WAEC Further Mathematics & Cambridge Additional Maths: Polynomials, Sequences & Series (AP/GP), Differential & Integral Calculus, Matrices & Vectors.",
        "guidance": "Show derivative and integral steps explicitly and verify boundary limits on definite integrals.",
        "modules": [
            ("Module 1: Polynomials, Remainder/Factor Theorem & AP/GP Series", "Factorizing Cubics, Sum of Arithmetic & Geometric Progressions & Sum to Infinity",
             "If f(a) = 0, then (x − a) is a factor of polynomial f(x). A Geometric Progression converges to S∞ = a / (1 − r) when |r| < 1.",
             "1. Test factors of the constant term to find the first root of a cubic.\n2. Apply Tn = a + (n − 1)d for AP and Tn = ar^(n−1) for GP.",
             "ARTICULATION DRILL: 'pol-y-NO-mi-al', 'ge-o-MET-ric pro-GRES-sion', 'con-VER-gent'.",
             "Q1. Find the sum to infinity of the GP: 12 + 6 + 3 + 1.5 + ...\nA) 18\nB) 24\nC) 36\nD) 12\nAnswer: B - a = 12, r = 0.5; S∞ = 12 / (1 − 0.5) = 24.\n\nQ2. If f(x) = x³ − 4x² + x + 6, evaluate f(2).\nA) 0\nB) 4\nC) −2\nD) 8\nAnswer: A - 8 − 16 + 2 + 6 = 0, confirming (x − 2) is a factor."),
            ("Module 2: Differential & Integral Calculus", "Differentiation (dy/dx = nx^(n−1)), Turning Points, Maxima/Minima & Definite Integrals",
             "Differentiation measures instantaneous rate of change and gradient; integration reverses differentiation and computes area under curves.",
             "1. Set dy/dx = 0 to locate stationary (turning) points.\n2. Use d²y/dx² > 0 for minimum and d²y/dx² < 0 for maximum.",
             "ARTICULATION DRILL: 'dif-fer-en-ti-A-tion', 'in-te-GRA-tion', 'sta-TION-a-ry POINT'.",
             "Q1. Differentiate y = 4x³ − 5x + 7 with respect to x.\nA) 12x² − 5\nB) 12x³ − 5\nC) 4x² − 5\nD) 12x² + 7\nAnswer: A - dy/dx = 3(4)x² − 5 = 12x² − 5.\n\nQ2. Evaluate ∫(3x²) dx from x = 0 to x = 2.\nA) 6\nB) 8\nC) 12\nD) 4\nAnswer: B - [x³]₀² = 2³ − 0³ = 8."),
            ("Module 3: Matrices, Determinants & Vector Dot Product", "2×2 Matrix Multiplication, Determinant (ad − bc), Inverse Matrix & Vector Projections",
             "A 2×2 matrix has an inverse only if its determinant Δ = ad − bc is non-zero (non-singular).",
             "1. Compute Δ = ad − bc.\n2. Swap main diagonal elements, negate off-diagonal elements, and divide by Δ.",
             "ARTICULATION DRILL: 'de-TER-mi-nant', 'non-SIN-gu-lar MA-trix', 'sca-lar PROD-uct'.",
             "Q1. Find the determinant of matrix [[4, 3], [2, 5]].\nA) 14\nB) 26\nC) 20\nD) 6\nAnswer: A - (4 × 5) − (3 × 2) = 20 − 6 = 14.\n\nQ2. Two non-zero vectors are perpendicular if their dot (scalar) product is:\nA) 1\nB) 0\nC) −1\nD) ∞\nAnswer: B - a · b = |a||b|cos 90° = 0."),
        ],
    },
    {
        "slug": "sss-science-geography",
        "title": "SS 1–3 Geography (WAEC / NECO / IGCSE Physical, Human & Map Reading)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Science Arm",
        "hours": 22,
        "desc": "Complete WAEC/NECO & IGCSE Geography: Map Reading & Scale, Earth Structure & Rocks, Climate & Vegetation, Population & Settlement, and Regional Geography.",
        "guidance": "Practice 4-figure and 6-figure grid references, cross-section profiles, and gradient calculations on topographical map extracts.",
        "modules": [
            ("Module 1: Topographical Map Reading, Grid References & Gradient", "6-Figure Grid References, Scale Conversions, Contour Relief & Gradient Calculation",
             "Contour lines connect points of equal elevation above sea level. Closely spaced contours indicate steep slopes; widely spaced contours indicate gentle slopes.",
             "1. Read Eastings first, then Northings ('along the corridor, up the stairs').\n2. Compute Gradient = Vertical Interval (VI) / Horizontal Equivalent (HE).",
             "ARTICULATION DRILL: 'to-po-GRAPH-i-cal MAP', 'con-TOUR in-TER-val', 'GRAD-i-ent'.",
             "Q1. Which map feature is shown by closely packed concentric contour lines?\nA) A flat floodplain\nB) A steep conical hill or mountain peak\nC) A lake basin\nD) A coastal beach\nAnswer: B - Closely spaced contours represent rapid elevation rise.\n\nQ2. On a 1:50,000 map, what ground distance does 4 cm represent?\nA) 0.5 km\nB) 2.0 km\nC) 4.0 km\nD) 20.0 km\nAnswer: B - 4 cm × 50,000 = 200,000 cm = 2,000 m = 2.0 km."),
            ("Module 2: Rocks, Weathering, River Processes & Climate Zones", "Igneous/Sedimentary/Metamorphic Rocks, Erosion/Deposition & Koppen Climate Belts",
             "Rocks cycle continuously between Igneous (cooled magma), Sedimentary (layered/fossil-bearing), and Metamorphic (altered by heat and pressure).",
             "1. Contrast physical weathering (exfoliation/frost) with chemical weathering (carbonation/oxidation).\n2. Trace river landforms from upper-course V-valleys to lower-course meanders and deltas.",
             "ARTICULATION DRILL: 'met-a-MOR-phic', 'sed-i-MEN-ta-ry', 'ex-fo-li-A-tion'.",
             "Q1. Which rock type commonly contains fossils and forms in distinct layers?\nA) Granite (Igneous)\nB) Limestone / Sandstone (Sedimentary)\nC) Marble (Metamorphic)\nD) Basalt\nAnswer: B - Sedimentary rocks accumulate in strata that preserve fossils.\n\nQ2. What causes the seasons and varying day lengths on Earth?\nA) Earth's distance from the Moon\nB) The 23.5° tilt of Earth's axis as it revolves around the Sun\nC) Ocean tides\nD) Wind direction\nAnswer: B - Axial tilt during orbital revolution drives seasonal solar angles."),
            ("Module 3: Population Dynamics, Urbanization & Regional Economic Geography", "Demographic Transition, Rural-Urban Migration, Transport & ECOWAS Trade",
             "Rapid urbanization creates economic hubs alongside housing, waste, and transport planning challenges.",
             "1. Analyze push and pull factors driving rural-urban migration.\n2. Map major agricultural and mineral resource belts across West Africa.",
             "ARTICULATION DRILL: 'ur-ban-i-ZA-tion', 'de-mo-GRAPH-ic tran-SI-tion', 'in-fra-STRUC-ture'.",
             "Q1. Which factor is a 'pull factor' attracting people to cities?\nA) Rural drought\nB) Better employment, higher education, and healthcare facilities\nC) Soil erosion\nD) Crop failure\nAnswer: B - Pull factors are perceived opportunities in destination cities.\n\nQ2. Why are navigable rivers, railways, and ports vital to regional trade?\nA) They reduce bulk transport costs between inland producers and markets\nB) They stop industrialization\nC) They replace agriculture\nD) They prevent imports\nAnswer: A - Efficient transport lowers unit logistics costs."),
        ],
    },
    {
        "slug": "sss-science-agriculture",
        "title": "SS 1–3 Agricultural Science (WAEC / NECO / IGCSE Science Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Science Arm",
        "hours": 22,
        "desc": "Complete WAEC/NECO Agricultural Science: Soil Science & Fertilizers, Crop Production & Genetics, Animal Nutrition & Health, Agricultural Economics & Practicals.",
        "guidance": "Practice identifying soil horizons, fertilizer NPK ratios, crop diseases, and livestock feed formulation calculations.",
        "modules": [
            ("Module 1: Soil Formation, Soil Profile, pH & Inorganic/Organic Fertilizers", "O/A/B/C/D Horizons, Soil Acidity Correction (Liming) & NPK Fertilizer Calculations",
             "Topsoil (Horizon A) contains the highest organic humus and microbial activity. Acidic soils are corrected by applying agricultural lime (CaCO₃).",
             "1. Sketch and label the 4 main soil horizons.\n2. Interpret NPK 15-15-15 (15% Nitrogen, 15% Phosphorus, 15% Potassium).",
             "ARTICULATION DRILL: 'soil HO-ri-zon', 'ni-tro-GEN-ous FER-ti-liz-er', 'lim-ING'.",
             "Q1. Which soil horizon is richest in humus and plant roots?\nA) Horizon A (Topsoil)\nB) Horizon B (Subsoil)\nC) Horizon C (Parent rock)\nD) Horizon D (Bedrock)\nAnswer: A - Topsoil holds organic matter and active root systems.\n\nQ2. What is applied to raise the pH of overly acidic farmland?\nA) Sulfuric acid\nB) Agricultural lime (Calcium carbonate)\nC) Table salt\nD) Engine oil\nAnswer: B - Lime neutralizes soil acidity."),
            ("Module 2: Crop Husbandry, Pest/Disease Control & Plant Breeding", "Nursery Practices, Cultural/Biological/Chemical Control & Hybrid Vigor",
             "Integrated Pest Management (IPM) combines crop rotation, resistant varieties, biological predators, and targeted safe pesticides.",
             "1. Compare cultural, biological, and chemical pest control.\n2. Explain selective breeding and hybridization for disease resistance.",
             "ARTICULATION DRILL: 'in-te-GRA-ted PEST MAN-age-ment', 'hy-brid-i-ZA-tion'.",
             "Q1. Introducing ladybird beetles to feed on crop aphids is an example of:\nA) Chemical control\nB) Biological pest control\nC) Burning\nD) Flooding\nAnswer: B - Biological control uses natural predators.\n\nQ2. Why is staking practiced in yam and tomato cultivation?\nA) To bury leaves\nB) To expose leaves to sunlight and keep fruits off damp soil rot\nC) To stop photosynthesis\nD) To dry roots\nAnswer: B - Staking maximizes light capture and reduces fungal rot."),
            ("Module 3: Animal Nutrition, Ration Formulation & Agricultural Economics", "Maintenance vs. Production Rations, Pearson Square Method & Demand/Supply Elasticity",
             "Farm profitability depends on least-cost balanced livestock rations and understanding seasonal price fluctuations.",
             "1. Use the Pearson Square to blend energy (maize) and protein (soybean/groundnut cake) feeds.\n2. Distinguish fixed farm costs (land, tractor) from variable costs (seed, feed).",
             "ARTICULATION DRILL: 'main-TE-nance RA-tion', 'var-i-A-ble COSTS', 'sub-SI-dy'.",
             "Q1. What is a 'production ration' in animal husbandry?\nA) Feed given only to keep an animal alive without weight gain\nB) Extra nutrient-dense feed supplied for milk, egg, or meat production\nC) Water only\nD) Pasture grass alone\nAnswer: B - Production rations support growth, lactation, or laying.\n\nQ2. Which farm expense is a variable cost?\nA) Tractor purchase\nB) Land lease\nC) Poultry feed and vaccines that rise with flock size\nD) Barn construction\nAnswer: C - Variable costs scale directly with output volume."),
        ],
    },

    # ================= SENIOR SECONDARY — ARTS & HUMANITIES ARM =================
    {
        "slug": "sss-arts-literature-in-english",
        "title": "SS 1–3 Literature-in-English (WAEC / NECO / IGCSE Arts Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Arts & Humanities Arm",
        "hours": 22,
        "desc": "WAEC/NECO & IGCSE Literature-in-English: Literary Appreciation, Unseen Poetry & Prose, African & Non-African Drama, Narrative Technique & Critical Essay Writing.",
        "guidance": "Train students to quote brief textual evidence and analyze HOW literary devices create meaning rather than merely retelling the plot.",
        "modules": [
            ("Module 1: Literary Appreciation & Unseen Poetry Analysis", "Tone, Mood, Imagery, Enjambment, Caesura, Rhyme Scheme & Metaphorical Diction",
             "Unseen poetry analysis requires examining speaker persona, tone, imagery, and structural sound patterns rather than summarizing lines.",
             "1. Identify the speaker and the central tension in stanza 1.\n2. Quote exact words/images and explain their emotional effect.\n3. Label rhyme schemes (ABAB, AABB) accurately.",
             "ARTICULATION DRILL: 'en-JAMB-ment', 'cae-SU-ra', 'ox-y-MO-ron', 'sy-NEC-do-che'.",
             "Q1. What is 'caesura' in poetry?\nA) The title of a poem\nB) A deliberate pause near the middle of a poetic line marked by punctuation\nC) A 14-line sonnet\nD) End rhyme\nAnswer: B - Caesura creates dramatic rhythmic pause mid-line.\n\nQ2. In WAEC Literature essays, why is pure plot summary penalized?\nA) Plots do not exist\nB) Examiners award marks for analytical argument supported by textual evidence, not mere storytelling\nC) Summaries are too short\nD) Quotations are banned\nAnswer: B - Critical analysis answers the prompt's thematic or stylistic focus."),
            ("Module 2: Drama Analysis — Tragedy, Comedy, Tragicomedy & Dramatic Irony", "Aristotelian Tragic Flaw (Hamartia), Soliloquy, Aside, Dramatic Irony & Stagecraft",
             "Drama achieves tension through conflict, dramatic irony (when the audience knows a truth the character does not), and revealing soliloquies.",
             "1. Distinguish a Soliloquy (character alone speaking inner thoughts) from an Aside (brief remark to audience unheard by others on stage).\n2. Analyze how a protagonist's tragic flaw drives the climax.",
             "ARTICULATION DRILL: 'so-LIL-o-quy', 'ha-MAR-ti-a', 'ca-THAR-sis', 'dram-AT-ic I-ro-ny'.",
             "Q1. When the audience knows a character is walking into a trap that the character believes is safe, this is:\nA) Verbal irony\nB) Dramatic irony\nC) Alliteration\nD) Euphemism\nAnswer: B - Dramatic irony exploits superior audience knowledge.\n\nQ2. How does a soliloquy differ from a monologue?\nA) A soliloquy is spoken by a character alone on stage revealing private inner thoughts\nB) A soliloquy is sung\nC) Monologues have no words\nD) They are identical\nAnswer: A - Soliloquies expose unguarded internal conflict."),
            ("Module 3: Prose Fiction — Narrative Point of View, Plot & Characterization", "First-Person vs. Omniscient Narrator, Flashback, Foreshadowing & Flat vs. Round Characters",
             "Authors shape reader sympathy through narrative perspective (first-person 'I' vs. third-person omniscient) and dynamic character growth.",
             "1. Contrast round/dynamic characters (who evolve) with flat/static characters.\n2. Trace how flashbacks and foreshadowing build suspense.",
             "ARTICULATION DRILL: 'om-NIS-cient nar-RA-tor', 'fore-SHAD-ow-ing', 'pro-TAG-o-nist'.",
             "Q1. Which narrative point of view allows the narrator to know the thoughts and feelings of all characters?\nA) First-person limited\nB) Third-person omniscient\nC) Second-person\nD) Objective camera\nAnswer: B - An omniscient ('all-knowing') narrator accesses multiple minds.\n\nQ2. What is foreshadowing in a novel?\nA) Ending the story\nB) Subtle hints or clues early in the narrative that anticipate later events\nC) Listing chapters\nD) Describing clothing only\nAnswer: B - Foreshadowing prepares the reader for upcoming plot developments."),
        ],
    },
    {
        "slug": "sss-arts-government",
        "title": "SS 1–3 Government & Political Science (WAEC / NECO Arts Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Arts & Humanities Arm",
        "hours": 22,
        "desc": "Complete WAEC/NECO Government: Political Concepts & Ideologies, Constitutions & Federalism, Pre-Colonial & Colonial Administration, Constitutional Development & International Organizations (ECOWAS, AU, UN).",
        "guidance": "Compare pre-colonial Igbo village democracy, Yoruba checks-and-balances (Oyo Mesi), and Hausa/Fulani emirate administration side-by-side.",
        "modules": [
            ("Module 1: Power, Authority, Sovereignty, Federalism & Constitutions", "Unitary vs. Federal Systems, Written/Rigid Constitutions & Delegated Legislation",
             "Federalism divides constitutional powers between a central government and constituent states/regions to accommodate diversity.",
             "1. Compare Exclusive, Concurrent, and Residual legislative lists.\n2. Explain why multi-ethnic nations adopt federal constitutions.",
             "ARTICULATION DRILL: 'sov-er-EIGN-ty', 'fed-er-AL-ism', 'le-GIT-i-ma-cy'.",
             "Q1. In a federal constitution, which legislative list belongs solely to the central (federal) government?\nA) Residual list\nB) Exclusive list\nC) Concurrent list\nD) Local list\nAnswer: B - Defense, currency, and foreign affairs sit on the Exclusive list.\n\nQ2. What distinguishes Authority from raw Power?\nA) Authority is recognized, legitimate right to command obedience\nB) Authority uses weapons only\nC) Power is always legal\nD) There is no difference\nAnswer: A - Authority rests on legitimacy and consent."),
            ("Module 2: Pre-Colonial Governance & Nigerian Constitutional Evolution", "Hausa/Fulani, Yoruba & Igbo Systems, Indirect Rule, Clifford to 1999 Constitutions",
             "Pre-colonial Nigerian societies operated distinct governance models: centralized emirates, constitutional monarchy (Oyo), and decentralized consensus assemblies (Igbo).",
             "1. Trace key constitutional milestones: Clifford (1922 elective principle), Richards (1946 regionalism), Macpherson (1951), Lyttleton (1954 true federalism), Independence (1960), Republican (1963).",
             "ARTICULATION DRILL: 'de-cen-tral-IZED', 'e-LEC-tive PRIN-ci-ple', 're-PUB-li-can'.",
             "Q1. Which colonial constitution introduced the elective principle in Nigeria in 1922?\nA) Richards Constitution\nB) Clifford Constitution\nC) Lyttleton Constitution\nD) Macpherson Constitution\nAnswer: B - The 1922 Clifford Constitution introduced elected legislative seats in Lagos and Calabar.\n\nQ2. Which pre-colonial Nigerian political system operated without a centralized monarch, relying on village assemblies and age grades?\nA) Sokoto Caliphate\nB) Pre-colonial Igbo political system\nC) Benin Kingdom\nD) Kanem-Borno\nAnswer: B - Igbo governance was decentralized and consensus-based."),
            ("Module 3: Foreign Policy & International Organizations (ECOWAS, AU, UN, Commonwealth)", "Non-Alignment, Africa as Centerpiece, ECOWAS Protocols & UN Security Council",
             "International organizations promote collective security, regional trade integration, and peaceful diplomacy.",
             "1. Outline the organs of the United Nations (General Assembly, Security Council, ICJ, Secretariat).\n2. Explain ECOWAS free movement and regional peacekeeping goals.",
             "ARTICULATION DRILL: 'non-a-LIGN-ment', 'col-LEC-tive se-CU-ri-ty', 'di-PLO-ma-cy'.",
             "Q1. Where is the headquarters of the Economic Community of West African States (ECOWAS) Commission located?\nA) Accra, Ghana\nB) Abuja, Nigeria\nC) Dakar, Senegal\nD) Monrovia, Liberia\nAnswer: B - The ECOWAS Commission is headquartered in Abuja.\n\nQ2. Which UN organ bears primary responsibility for maintaining international peace and security?\nA) Trusteeship Council\nB) Security Council\nC) UNESCO\nD) WHO\nAnswer: B - The UN Security Council oversees international peace and security."),
        ],
    },
    {
        "slug": "sss-arts-history",
        "title": "SS 1–3 History (West African, African & World History — WAEC / IGCSE)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Arts & Humanities Arm",
        "hours": 20,
        "desc": "WAEC/NECO & IGCSE History: Historiography & Primary Sources, Empires of Western Sudan (Ghana, Mali, Songhai), Trans-Saharan & Atlantic Trade, Nationalism & Decolonization.",
        "guidance": "Train students to evaluate oral traditions, archaeology, and written chronicles critically when constructing historical arguments.",
        "modules": [
            ("Module 1: Historical Sources & Empires of the Western Sudan", "Oral Tradition, Archaeology, Ghana, Mali (Mansa Musa) & Songhai (Askia Muhammad)",
             "Historians reconstruct African history by cross-checking oral traditions, archaeological finds, and Arabic/European chronicles.",
             "1. Analyze how gold-salt trans-Saharan trade powered Ghana, Mali, and Songhai.\n2. Evaluate Timbuktu's role as a center of Islamic scholarship.",
             "ARTICULATION DRILL: 'his-to-ri-OG-ra-phy', 'trans-Sa-HA-ran TRADE', 'chron-i-CLES'.",
             "Q1. Which West African city became a renowned center of learning and manuscripts under the Mali and Songhai Empires?\nA) Timbuktu\nB) Cape Town\nC) Nairobi\nD) Mombasa\nAnswer: A - Timbuktu housed Sankore University and thousands of scholarly manuscripts.\n\nQ2. Why must historians cross-check oral traditions with archaeological evidence?\nA) To ignore elders\nB) To verify chronology and eliminate bias across independent sources\nC) Archaeology has no dates\nD) Oral history is written\nAnswer: B - Corroboration strengthens historical accuracy."),
            ("Module 2: Legitimate Commerce, Scramble for Africa & Colonial Resistance", "Abolition, Palm Oil Trade, Berlin Conference (1884–85) & African Resistance Leaders",
             "Following the abolition of the transatlantic slave trade, European commercial rivalries culminated in the 1884–1885 Berlin Conference partition of Africa.",
             "1. Examine resistance by leaders such as King Jaja of Opobo, Nana Olomu, Oba Ovonramwen, and Samori Toure.\n2. Compare British Indirect Rule with French Assimilation policy.",
             "ARTICULATION DRILL: 'par-TI-tion', 'as-sim-i-LA-tion', 'sov-er-EIGN-ty'.",
             "Q1. What was the primary purpose of the 1884–1885 Berlin Conference?\nA) To grant African independence\nB) To establish European rules for partitioning Africa into colonial spheres\nC) To build African universities\nD) To end industrialization\nAnswer: B - European powers negotiated territorial claims without African representation.\n\nQ2. Which coastal ruler resisted British monopoly encroachment on the palm oil trade in the Niger Delta?\nA) King Jaja of Opobo\nB) Mansa Musa\nC) Sundiata Keita\nD) Shaka Zulu\nAnswer: A - King Jaja defended Opobo's direct commercial autonomy."),
            ("Module 3: Nationalist Movements, Independence & Post-Independence Nation-Building", "WASU, NYM, Pan-Africanism, Independence Struggles & Regional Integration",
             "Educated nationalists, trade unions, press editors, and Pan-African solidarity accelerated African independence in the mid-20th century.",
             "1. Trace the roles of Nnamdi Azikiwe, Obafemi Awolowo, Ahmadu Bello, Kwame Nkrumah, and Julius Nyerere.\n2. Analyze post-independence economic and educational development priorities.",
             "ARTICULATION DRILL: 'de-col-o-ni-ZA-tion', 'Pan-Af-ri-CAN-ism', 'na-tion-AL-ism'.",
             "Q1. Which country became the first sub-Saharan African nation to win independence from colonial rule in 1957?\nA) Nigeria\nB) Ghana (led by Kwame Nkrumah)\nC) Kenya\nD) Zimbabwe\nAnswer: B - Ghana achieved independence on March 6, 1957.\n\nQ2. How did nationalist newspapers contribute to independence movements?\nA) They supported colonial taxation\nB) They raised political awareness and exposed colonial injustices\nC) They banned elections\nD) They avoided politics\nAnswer: B - Papers like the West African Pilot mobilized mass civic consciousness."),
        ],
    },
    {
        "slug": "sss-arts-religious-moral-studies",
        "title": "SS 1–3 Religious & Moral Studies (CRS / IS & Ethics — WAEC / NECO)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Arts & Humanities Arm",
        "hours": 18,
        "desc": "WAEC/NECO Christian Religious Studies & Islamic Studies: Leadership & Social Justice, Faith & Moral Conduct, Forgiveness, Peace & Interfaith Harmony.",
        "guidance": "Focus on textual accuracy, moral application to modern youth leadership, and peaceful interfaith coexistence.",
        "modules": [
            ("Module 1: Servant Leadership, Justice & Integrity in Sacred Texts", "Joseph, Moses, David, Prophet Muhammad (SAW) & Moral Accountability",
             "Authentic spiritual leadership prioritizes justice, humility, stewardship, and care for the vulnerable over personal enrichment.",
             "1. Analyze examples of upright stewardship and resistance to corruption.\n2. Connect scriptural principles of justice to modern school and public leadership.",
             "ARTICULATION DRILL: 'stew-ARD-ship', 'righ-TEOUS-ness', 'ac-count-a-BIL-i-ty'.",
             "Q1. Which quality distinguished Joseph's administration in Egypt?\nA) Selfish hoarding\nB) Foresight, integrity, and disciplined resource planning during plenty and famine\nC) Neglect of duty\nD) Bribery\nAnswer: B - Joseph's strategic stewardship saved entire nations from famine.\n\nQ2. What does social justice require of leaders?\nA) Favoring relatives only\nB) Fair, impartial treatment of all people regardless of wealth or status\nC) Ignoring the poor\nD) Breaking promises\nAnswer: B - Impartiality and protection of the vulnerable define social justice."),
            ("Module 2: Forgiveness, Reconciliation & Family/Community Ethics", "The Prodigal Son, Philemon, Patience, Honesty & Respect for Parents",
             "Forgiveness and reconciliation heal broken relationships and restore peace in families, schools, and communities.",
             "1. Contrast vengeance with constructive reconciliation.\n2. Outline mutual responsibilities between parents, teachers, and youth.",
             "ARTICULATION DRILL: 'rec-on-cil-i-A-tion', 'for-GIVE-ness', 'com-PAS-sion'.",
             "Q1. In the Parable of the Prodigal Son, what attitude did the father show upon his son's return?\nA) Harsh rejection\nB) Unconditional forgiveness and joyful restoration\nC) Indifference\nD) Public shaming\nAnswer: B - The parable illustrates redemptive grace and forgiveness.\n\nQ2. Why is forgiveness essential for community peace?\nA) It encourages wrongdoing\nB) It breaks cycles of retaliation and restores social harmony\nC) It erases memory\nD) It avoids justice\nAnswer: B - Forgiveness halts endless cycles of vengeance."),
            ("Module 3: Civic Obedience, Religious Tolerance & Peaceful Coexistence", "Respecting Human Dignity, Dialogue Across Faiths & National Peace",
             "Pluralistic societies flourish when citizens practice religious tolerance, mutual respect, and constructive dialogue.",
             "1. Identify shared ethical values across faiths: honesty, charity, respect for life, and peace.\n2. Practice respectful dialogue in diverse classrooms.",
             "ARTICULATION DRILL: 'co-ex-IS-tence', 'mu-tu-al re-SPECT', 'tol-ER-ance'.",
             "Q1. How does religious tolerance strengthen a diverse nation?\nA) By forcing uniformity\nB) By fostering mutual respect, peaceful cooperation, and national stability\nC) By banning dialogue\nD) By isolating communities\nAnswer: B - Mutual respect allows diverse citizens to collaborate peacefully.\n\nQ2. Which shared moral principle unites major world faiths?\nA) Deception\nB) Treating others with the fairness and kindness you wish to receive\nC) Greed\nD) Hatred\nAnswer: B - The Golden Rule of reciprocity is universal."),
        ],
    },

    # ================= SENIOR SECONDARY — COMMERCIAL & BUSINESS ARM =================
    {
        "slug": "sss-commercial-financial-accounting",
        "title": "SS 1–3 Financial Accounting (WAEC / NECO / IGCSE Commercial Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Commercial Arm",
        "hours": 26,
        "desc": "Complete WAEC/NECO & IGCSE Financial Accounting: Double-Entry & Trial Balance, Bank Reconciliation, Control Accounts, Final Accounts with Adjustments, Partnership & Manufacturing Accounts.",
        "guidance": "Enforce proper T-account formatting, date columns, narration lines, and balance sheet equality (Assets = Capital + Liabilities).",
        "modules": [
            ("Module 1: Double-Entry Principles, Books of Original Entry & Trial Balance", "Debit/Credit Rules, Three-Column Cash Book, Petty Cash (Imprest) & Trial Balance",
             "Every financial transaction has a dual effect: Debit the receiver/asset/expense; Credit the giver/liability/income.",
             "1. Record cash discounts allowed (Debit) and discounts received (Credit) in the Three-Column Cash Book.\n2. Extract ledger balances to verify Debit total = Credit total in the Trial Balance.",
             "ARTICULATION DRILL: 'im-PREST SYS-tem', 'con-TRA EN-try', 'tri-AL BAL-ance'.",
             "Q1. When cash is withdrawn from the bank for office use, how is it recorded in the Three-Column Cash Book?\nA) Debit Bank, Credit Cash\nB) Debit Cash, Credit Bank (Contra Entry 'C')\nC) Debit Sales, Credit Cash\nD) Omit completely\nAnswer: B - Both Cash and Bank columns are affected, marked 'C' for contra entry.\n\nQ2. Which error does a Trial Balance NOT detect?\nA) Single-sided posting\nB) Complete omission of a transaction from both Debit and Credit ledgers\nC) Wrong addition of the Debit column\nD) Posting ₦500 as ₦50 on one side\nAnswer: B - An error of complete omission leaves Debits equal to Credits."),
            ("Module 2: Bank Reconciliation Statements & Control Accounts", "Unpresented Cheques, Uncredited Lodgements, Bank Charges & Sales/Purchases Ledger Control",
             "Bank Reconciliation explains differences between the Cash Book bank balance and the Bank Statement balance.",
             "1. Update the Cash Book first with bank charges, standing orders, and credit transfers.\n2. Add unpresented cheques and subtract uncredited lodgements to match the Bank Statement.",
             "ARTICULATION DRILL: 'un-pre-SENT-ed CHEQUES', 'un-CRED-it-ed LODGE-ments', 'rec-on-cil-i-A-tion'.",
             "Q1. Cheques issued by a business to suppliers that have not yet been presented to the bank are called:\nA) Uncredited lodgements\nB) Unpresented cheques\nC) Dishonored cheques\nD) Standing orders\nAnswer: B - Unpresented cheques have been credited in the Cash Book but not yet debited by the bank.\n\nQ2. What is the main purpose of Control Accounts?\nA) To calculate staff salaries\nB) To check the arithmetical accuracy of the Sales and Purchases Ledgers independently\nC) To replace the Balance Sheet\nD) To avoid audits\nAnswer: B - Control accounts summarize total debtors and creditors to locate ledger errors quickly."),
            ("Module 3: Final Accounts with End-of-Year Adjustments & Partnership Accounts", "Accruals, Prepayments, Depreciation (Straight-Line & Reducing Balance) & Appropriation Account",
             "Accrual accounting matches revenues and expenses to the exact period incurred, adjusting for prepaid expenses, accrued bills, and asset depreciation.",
             "1. Add accrued expenses and subtract prepaid expenses in the Profit & Loss Account.\n2. Compute Straight-Line Depreciation = (Cost − Residual Value) / Useful Life.",
             "ARTICULATION DRILL: 'de-pre-ci-A-tion', 'ac-CRU-als', 'pre-PAY-ments', 'ap-pro-pri-A-tion'.",
             "Q1. A machine costs ₦500,000 with an estimated scrap value of ₦50,000 after 5 years. What is annual straight-line depreciation?\nA) ₦100,000\nB) ₦90,000\nC) ₦110,000\nD) ₦50,000\nAnswer: B - (₦500,000 − ₦50,000) ÷ 5 = ₦90,000 per year.\n\nQ2. Where does prepaid rent at year-end appear on the Balance Sheet?\nA) Current Liability\nB) Current Asset\nC) Long-term Liability\nD) Capital\nAnswer: B - Prepaid expenses represent future economic benefit (Current Asset)."),
        ],
    },
    {
        "slug": "sss-commercial-economics",
        "title": "SS 1–3 Economics (WAEC / NECO / Cambridge IGCSE Commercial Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Commercial Arm",
        "hours": 24,
        "desc": "Complete WAEC/NECO & IGCSE Economics: Scarcity & Opportunity Cost, Demand/Supply & Elasticity, Production & Cost Curves, Market Structures, Money & Banking, National Income & International Trade.",
        "guidance": "Require clearly labeled supply-and-demand diagrams showing equilibrium shifts (P0/Q0 to P1/Q1) alongside quantitative elasticity calculations.",
        "modules": [
            ("Module 1: Basic Economic Concepts, Demand, Supply & Price Elasticity", "Scarcity, Opportunity Cost, Equilibrium Price & PED = (%ΔQd) / (%ΔP)",
             "Because resources are scarce relative to unlimited human wants, every choice incurs an opportunity cost—the next best alternative forgone.",
             "1. Distinguish movement along a demand curve (price change) from a shift of the curve (income/taste change).\n2. Compute Price Elasticity of Demand: PED > 1 is elastic; PED < 1 is inelastic.",
             "ARTICULATION DRILL: 'op-por-TU-ni-ty COST', 'e-las-TIC-i-ty', 'e-qui-LIB-ri-um'.",
             "Q1. When the price of a good rises by 10% and quantity demanded falls by 25%, what is the Price Elasticity of Demand?\nA) 0.4 (Inelastic)\nB) 2.5 (Elastic)\nC) 15.0\nD) 1.0 (Unitary)\nAnswer: B - |−25% ÷ 10%| = 2.5 (> 1, elastic demand).\n\nQ2. What happens to equilibrium price when demand increases while supply remains constant?\nA) Equilibrium price falls\nB) Equilibrium price rises\nC) Equilibrium price stays unchanged\nD) Supply disappears\nAnswer: B - Upward shift of demand against fixed supply raises equilibrium price."),
            ("Module 2: Production, Division of Labor, Cost Curves & Market Structures", "Total/Average/Marginal Cost, Economies of Scale & Perfect Competition vs. Monopoly",
             "Specialization increases output per worker. In the short run, Total Cost = Fixed Cost + Variable Cost (TC = FC + VC).",
             "1. Calculate Marginal Cost (MC) = ΔTC / ΔQ.\n2. Compare Perfect Competition (many firms, homogeneous product, price taker) with Monopoly (single seller, high barriers to entry).",
             "ARTICULATION DRILL: 'e-CON-o-mies of SCALE', 'mar-GI-nal COST', 'mo-NOP-o-ly'.",
             "Q1. Which cost remains constant even when factory output is zero in the short run?\nA) Variable Cost\nB) Fixed Cost (e.g., factory rent)\nC) Marginal Cost\nD) Packaging cost\nAnswer: B - Fixed costs do not vary with output in the short run.\n\nQ2. Why is a firm in Perfect Competition called a 'price taker'?\nA) It controls market supply\nB) Its output is too small to influence market price, so it accepts the prevailing equilibrium price\nC) It sets prices by law\nD) It has no competitors\nAnswer: B - Homogeneous goods and numerous sellers prevent individual price setting."),
            ("Module 3: Money, Central Banking, Inflation, National Income & International Trade", "Functions of Money, Monetary Policy (CRR/OMO), GDP vs. GNP & Comparative Advantage",
             "Central banks regulate money supply and inflation using Open Market Operations (OMO), Cash Reserve Ratio (CRR), and Monetary Policy Rate.",
             "1. Distinguish Demand-Pull Inflation from Cost-Push Inflation.\n2. Explain Comparative Advantage as the basis for international trade specialization.",
             "ARTICULATION DRILL: 'mon-e-TA-ry POL-i-cy', 'com-PAR-a-tive ad-VAN-tage', 'bal-ANCE of PAY-ments'.",
             "Q1. Which tool does a Central Bank use to reduce excess liquidity and curb inflation?\nA) Lowering reserve requirements\nB) Selling government treasury bills via Open Market Operations (OMO) and raising reserve ratios\nC) Printing more currency\nD) Cutting interest rates to zero\nAnswer: B - Selling securities absorbs commercial bank reserves.\n\nQ2. According to the Law of Comparative Advantage, a country should specialize in producing goods where it has:\nA) The highest absolute cost\nB) The lowest opportunity cost relative to trading partners\nC) Zero exports\nD) No labor force\nAnswer: B - Lower opportunity cost maximizes mutual trade gains."),
        ],
    },
    {
        "slug": "sss-commercial-commerce",
        "title": "SS 1–3 Commerce (WAEC / NECO Commercial Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Commercial Arm",
        "hours": 20,
        "desc": "Complete WAEC/NECO Commerce: Business Units (Sole Proprietorship, Partnership, Limited Companies), Banking & Stock Exchange, Insurance, Transport & Foreign Trade.",
        "guidance": "Compare Limited Liability Companies (PLC vs. LTD) and practice calculating customs duties and trade discounts.",
        "modules": [
            ("Module 1: Business Organizations — Sole Trader, Partnership & Limited Companies", "Unlimited vs. Limited Liability, Memorandum & Articles of Association & Public Corporations",
             "Incorporated limited companies enjoy separate legal personality—shareholders' liability is limited to their unpaid share capital.",
             "1. Contrast Private Limited Companies (Ltd) with Public Limited Companies (PLC).\n2. Explain the Memorandum of Association (external relations) vs. Articles of Association (internal rules).",
             "ARTICULATION DRILL: 'lim-it-ED li-a-BIL-i-ty', 'mem-o-RAN-dum of as-so-ci-A-tion'.",
             "Q1. What does 'Limited Liability' mean for a company shareholder?\nA) The company cannot make profit\nB) If the company fails, the shareholder loses only the amount invested in shares, not personal assets\nC) The shareholder pays all company debts\nD) Shares cannot be sold\nAnswer: B - Personal assets are shielded from corporate debts.\n\nQ2. Which document defines a company's relationship with the outside public and its authorized capital?\nA) Articles of Association\nB) Memorandum of Association\nC) Delivery Note\nD) Petty Cash Voucher\nAnswer: B - The Memorandum governs external corporate scope."),
            ("Module 2: Insurance Principles, Banking & The Stock Exchange", "Utmost Good Faith, Indemnity, Insurable Interest, Subrogation & Bull/Bear Markets",
             "Insurance pools risk based on core principles: Insurable Interest, Utmost Good Faith (Uberrimae Fidei), Indemnity, Contribution, and Subrogation.",
             "1. Explain why you cannot insure a stranger's house (lack of insurable interest).\n2. Contrast Primary Capital Market (IPOs) with Secondary Stock Exchange trading.",
             "ARTICULATION DRILL: 'in-DEM-ni-ty', 'sub-ro-GA-tion', 'in-SUR-a-ble IN-ter-est'.",
             "Q1. Which insurance principle prevents an insured person from making a profit out of a loss?\nA) Utmost Good Faith\nB) Principle of Indemnity\nC) Proximate Cause\nD) Speculation\nAnswer: B - Indemnity restores the insured to their pre-loss financial position.\n\nQ2. On a Stock Exchange, an investor who buys shares expecting prices to rise is called a:\nA) Bear\nB) Bull\nC) Stag\nD) Broker\nAnswer: B - Bulls anticipate rising ('bullish') markets."),
            ("Module 3: International Trade, Customs Procedures & Trade Terms", "Bill of Lading, Certificate of Origin, FOB, CIF & Balance of Trade vs. Balance of Payments",
             "Foreign trade uses standardized shipping documents (Bill of Lading, Consular Invoice) and Incoterms (FOB, CIF) to allocate freight and insurance costs.",
             "1. Distinguish Free on Board (FOB) from Cost, Insurance and Freight (CIF).\n2. Calculate Visible Balance of Trade = Visible Exports − Visible Imports.",
             "ARTICULATION DRILL: 'bill of LAD-ing', 'cer-TIF-i-cate of OR-i-gin', 'tar-IFF'.",
             "Q1. Which shipping document serves as a receipt for goods on board a ship, a contract of carriage, and a document of title?\nA) Waybill\nB) Bill of Lading\nC) Debit Note\nD) Cheque\nAnswer: B - The Bill of Lading transfers title to maritime cargo.\n\nQ2. What does a 'CIF' price quotation include?\nA) Cost of goods only\nB) Cost, Insurance, and Freight up to the destination port\nC) Local delivery only\nD) Customs duty only\nAnswer: B - CIF covers Cost, Insurance, and Freight."),
        ],
    },
    {
        "slug": "sss-commercial-marketing",
        "title": "SS 1–3 Marketing & Entrepreneurship (WAEC / NECO Commercial Arm)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Commercial Arm",
        "hours": 18,
        "desc": "WAEC/NECO Marketing & Entrepreneurship: The 4Ps Marketing Mix, Market Segmentation, Consumer Behavior, Branding & Packaging, Distribution Channels & Venture Pitching.",
        "guidance": "Have students analyze a real local product's 4Ps (Product, Price, Place, Promotion) and pitch a viable student enterprise.",
        "modules": [
            ("Module 1: Marketing Concepts & The 4Ps Marketing Mix", "Product, Price, Place, Promotion & Production vs. Market Orientation",
             "Market-oriented businesses research customer needs first and align Product, Price, Place, and Promotion to deliver superior value.",
             "1. Design a 4P strategy for a local food or tech product.\n2. Contrast Penetration Pricing with Price Skimming.",
             "ARTICULATION DRILL: 'seg-men-TA-tion', 'pen-e-TRA-tion PRIC-ing', 'val-ue prop-o-SI-tion'.",
             "Q1. Setting a low initial price to attract a large market share quickly is known as:\nA) Price skimming\nB) Penetration pricing\nC) Predatory dumping\nD) Monopoly rent\nAnswer: B - Penetration pricing accelerates mass adoption.\n\nQ2. Which 'P' of the marketing mix covers distribution channels, warehousing, and retail availability?\nA) Product\nB) Price\nC) Place\nD) Promotion\nAnswer: C - 'Place' ensures the product reaches customers at the right location and time."),
            ("Module 2: Market Segmentation, Consumer Behavior & Branding", "Demographic/Geographic/Psychographic Segmentation, Packaging & Brand Equity",
             "Segmentation divides a broad market into distinct buyer groups with shared needs so marketing budgets hit high-converting audiences.",
             "1. Segment a market by age/income (demographic), region (geographic), and lifestyle (psychographic).\n2. Explain how protective and informative packaging builds brand loyalty.",
             "ARTICULATION DRILL: 'de-mo-GRAPH-ic', 'psy-cho-GRAPH-ic', 'brand EQ-ui-ty'.",
             "Q1. Grouping customers by age, gender, income, and occupation is called:\nA) Geographic segmentation\nB) Demographic segmentation\nC) Random sampling\nD) Industrial grading\nAnswer: B - Demographics classify measurable population traits.\n\nQ2. Beyond protecting the product, what key marketing role does packaging play?\nA) Hiding ingredients\nB) Attracting attention on shelves and communicating brand identity and instructions\nC) Increasing spoilage\nD) Avoiding distribution\nAnswer: B - Packaging acts as a 'silent salesman' at the point of purchase."),
            ("Module 3: Distribution Channels, Personal Selling & Business Plan Execution", "Producer → Wholesaler → Retailer → Consumer, Sales Funnel & Unit Economics",
             "Choosing the right distribution channel balances market reach against profit margin.",
             "1. Compare direct-to-consumer sales with multi-tier wholesale/retail channels.\n2. Calculate gross margin per unit and break-even sales volume.",
             "ARTICULATION DRILL: 'whole-SAL-er', 're-TAIL-er', 'break-E-ven POINT'.",
             "Q1. Which distribution channel eliminates middlemen so the producer sells directly to the end user?\nA) Producer → Wholesaler → Retailer → Consumer\nB) Zero-level (Direct) channel: Producer → Consumer\nC) Agent → Wholesaler → Consumer\nD) Import broker only\nAnswer: B - Direct channels connect producers straight to buyers.\n\nQ2. What is the break-even point of a business?\nA) Maximum profit\nB) The sales volume where Total Revenue equals Total Cost (zero profit, zero loss)\nC) Bankruptcy\nD) Opening day\nAnswer: B - Above break-even, every additional unit generates net profit."),
        ],
    },

    # ================= SENIOR SECONDARY — TECHNICAL & TRADE/VOCATIONAL ARMS =================
    {
        "slug": "sss-technical-drawing-mechanics",
        "title": "SS 1–3 Technical Drawing & Engineering Graphics (WAEC / NABTEB)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Technical Arm",
        "hours": 24,
        "desc": "WAEC/NABTEB Technical Drawing: Geometric Constructions, First & Third Angle Orthographic Projection, Isometric & Oblique Drawing, Sectioning & Building/Machine Drawings.",
        "guidance": "Inspect line-weight contrast (dark crisp outlines vs. faint construction lines), title blocks, and projection symbols.",
        "modules": [
            ("Module 1: Line Types, Scales & Plane Geometric Constructions", "BS 308 Line Standards, Tangents, Polygons, Ellipse Construction & Diagonal Scales",
             "Engineering drawings communicate exact manufacturing dimensions using standardized line weights and geometric constructions.",
             "1. Use 2H/3H pencils for faint construction lines and HB/H for bold outlines.\n2. Construct regular polygons and tangents to circles accurately.",
             "ARTICULATION DRILL: 'or-tho-GRAPH-ic', 'tan-GEN-tial ARC', 'di-AG-o-nal SCALE'.",
             "Q1. Which line type represents hidden internal edges on an engineering drawing?\nA) Thick continuous line\nB) Thin short dashed line\nC) Long chain line\nD) Wavy freehand line\nAnswer: B - Short dashes indicate hidden details.\n\nQ2. What does a scale of 1:2 represent?\nA) Twice full size\nB) Half full size (reduction scale)\nC) Ten times full size\nD) Unscaled sketch\nAnswer: B - 1 unit on paper represents 2 units on the real part."),
            ("Module 2: First & Third Angle Orthographic Projection", "Front Elevation, End Elevation, Plan View & Projection Symbols",
             "Orthographic projection represents 3D engineering objects through aligned 2D views (Front, Plan, End).",
             "1. In First Angle Projection, the Plan sits directly BELOW the Front Elevation.\n2. In Third Angle Projection, the Plan sits directly ABOVE the Front Elevation.",
             "ARTICULATION DRILL: 'First Angle places the PLAN be-LOW the Front El-e-VA-tion.'",
             "Q1. In First Angle Orthographic Projection, where is the Plan view drawn relative to the Front Elevation?\nA) Directly above\nB) Directly below\nC) To the far left\nD) On a separate sheet\nAnswer: B - First Angle projects the top view onto the horizontal plane below.\n\nQ2. Why are projectors drawn between Front, Plan, and End views?\nA) For decoration\nB) To keep features strictly aligned in width and height across views\nC) To darken the paper\nD) To hide dimensions\nAnswer: B - Projectors guarantee dimensional correspondence."),
            ("Module 3: Isometric Projection, Sectioning & Building/Assembly Drawings", "30° Isometric Axes, Full/Half Sections, Hatching Lines (45°) & Floor Plans",
             "Sectional views cut away outer walls to expose internal machine bores, threads, or building foundations clearly.",
             "1. Draw section hatching lines at 45° spaced evenly (2–3 mm apart).\n2. Never section solid shafts, bolts, or webs lengthwise.",
             "ARTICULATION DRILL: 'i-so-MET-ric PRO-jec-tion', 'sec-TION-al HATCH-ing'.",
             "Q1. At what angle are standard section hatching lines drawn?\nA) 30°\nB) 45°\nC) 60°\nD) 90°\nAnswer: B - Section lines are drawn at 45° to the main outline.\n\nQ2. At what angle to the horizontal are isometric axes inclined?\nA) 30° left and 30° right\nB) 45° left and 45° right\nC) 15°\nD) 60°\nAnswer: A - Isometric axes rise at 30° on either side of the vertical axis."),
        ],
    },
    {
        "slug": "sss-trade-applied-electricity-solar",
        "title": "SS 1–3 Applied Electricity, Solar PV & Electronics (WAEC / NERDC Trade)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Trade & Vocational Arm",
        "hours": 24,
        "desc": "NERDC & WAEC Trade Subject: Electrical Installation Safety, AC/DC Circuits, Solar PV Sizing & MPPT Controllers, Multimeter Diagnostics & Soldering.",
        "guidance": "Enforce dead-circuit isolation checks, battery-first charge controller connection order, and insulated tool handling.",
        "modules": [
            ("Module 1: Electrical Safety, Domestic Wiring & Protective Devices", "MCBs, Fuses, Earthing, Ring/Radial Circuits & Multimeter Continuity Checks",
             "Circuit breakers (MCBs) and earthing protect lives and equipment from overloads and short-circuit faults.",
             "1. Verify zero voltage with a multimeter before opening any junction box.\n2. Connect Live (Brown/Red), Neutral (Blue/Black), and Earth (Green/Yellow) correctly.",
             "ARTICULATION DRILL: 'min-i-A-ture CIR-cuit BREAK-er', 'con-ti-NU-i-ty', 'EARTH-ing'.",
             "Q1. What is the function of an Earth wire in a 3-pin plug?\nA) To carry normal load current\nB) To safely conduct fault current to ground if a metal casing becomes live, tripping the breaker\nC) To increase voltage\nD) To dim lights\nAnswer: B - Earthing prevents lethal electric shock from metallic enclosures.\n\nQ2. Which meter setting checks whether a fuse or wire has an unbroken path?\nA) AC Voltage\nB) Continuity / Resistance (Ω) mode with power OFF\nC) DC Current\nD) Frequency\nAnswer: B - Continuity mode verifies unbroken conduction safely on unpowered circuits."),
            ("Module 2: Solar PV System Sizing, MPPT Charge Controllers & Inverters", "Load Audit (Watt-Hours), Panel Array Sizing, Battery Bank & Inverter Selection",
             "Accurate solar sizing calculates daily energy consumption (Watts × Hours) before sizing battery capacity, solar panels, and inverter rating.",
             "1. Sum appliance Watt-hours per day.\n2. Always connect the BATTERY to the charge controller FIRST before connecting solar panels.",
             "ARTICULATION DRILL: 'pho-to-vol-TA-ic', 'charge con-TROL-ler', 'in-VER-ter'.",
             "Q1. Four 50 W lamps run for 5 hours each night. What is the total daily energy demand?\nA) 200 Wh\nB) 1,000 Wh (1 kWh)\nC) 250 Wh\nD) 500 Wh\nAnswer: B - 4 × 50 W × 5 h = 1,000 Wh.\n\nQ2. Why must the battery be connected to a solar charge controller before the solar panel?\nA) To charge the panel\nB) So the controller detects system voltage (12V/24V/48V) before panel input arrives\nC) To cool the wires\nD) Order does not matter\nAnswer: B - Battery-first connection prevents over-voltage damage to the controller."),
            ("Module 3: Basic Electronics — Diodes, Rectifiers, Transistors & Soldering", "Half-Wave & Bridge Rectifiers, LED Polarity, NPN Switching & Cold-Joint Prevention",
             "Diodes conduct current in one direction only, enabling bridge rectifiers to convert AC into pulsating DC.",
             "1. Identify diode cathode band and LED longer anode leg.\n2. Heat both pad and component lead before applying rosin-core solder.",
             "ARTICULATION DRILL: 'rec-ti-fi-CA-tion', 'sem-i-con-DUC-tor', 'sol-DER-ing'.",
             "Q1. How many diodes are used in a standard full-wave bridge rectifier?\nA) 1\nB) 2\nC) 4\nD) 6\nAnswer: C - Four diodes rectify both halves of the AC cycle.\n\nQ2. What causes a dull, brittle 'cold solder joint'?\nA) Proper flux\nB) Insufficient heat or moving the joint while solder solidifies\nC) Clean copper pads\nD) Rosin-core solder\nAnswer: B - Movement during cooling or low iron heat prevents proper alloy bonding."),
        ],
    },
    {
        "slug": "sss-trade-computer-gsm-repairs",
        "title": "SS 1–3 Computer Hardware, GSM Repairs & Digital Trade (WAEC / NERDC Trade)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Trade & Vocational Arm",
        "hours": 24,
        "desc": "NERDC & WAEC Trade Subject: PC Architecture & OS Deployment, ESD Safety, Smartphone Charging/Display Diagnostics, Preventive Maintenance & SkillsContinua Tier 1–3 Bridge.",
        "guidance": "Enforce ESD wrist-strap grounding, battery disconnection before board work, and structured diagnostic job cards.",
        "modules": [
            ("Module 1: PC Internal Architecture, ESD Safety & OS Troubleshooting", "CPU, RAM, NVMe/SSD, BIOS/UEFI Boot Sequence & Electrostatic Discharge Prevention",
             "PC technicians diagnose boot, memory, and storage faults systematically while protecting sensitive CMOS chips from Electrostatic Discharge (ESD).",
             "1. Ground yourself with an ESD wrist strap before touching RAM or motherboards.\n2. Diagnose POST beep codes and verify SSD detection in UEFI/BIOS.",
             "ARTICULATION DRILL: 'e-lec-tro-STAT-ic dis-CHARGE', 'firm-WARE', 'di-ag-NOS-tics'.",
             "Q1. Why do technicians wear a grounded ESD wrist strap when handling RAM modules?\nA) To keep hands warm\nB) To safely drain static electricity that could silently destroy microchips\nC) To tighten screws\nD) To measure voltage\nAnswer: B - Static discharges of even 100 V can damage integrated circuits.\n\nQ2. Which component loses all stored data immediately when PC power is turned off?\nA) SSD\nB) RAM (Volatile Memory)\nC) Hard Disk Drive\nD) Flash drive\nAnswer: B - RAM is volatile working memory."),
            ("Module 2: Smartphone / GSM Diagnostics — Charging, Battery & Display Systems", "USB-C / Micro-USB Port Testing, Li-Ion Battery Health, LCD/OLED Flex Safety",
             "Most smartphone faults trace to charging ports, degraded lithium-ion batteries, or loose display flex connectors.",
             "1. Always disconnect the battery flex connector FIRST before unplugging screen or camera cables.\n2. Inspect charging ports for lint/corrosion and test voltage output.",
             "ARTICULATION DRILL: 'lith-i-UM I-on', 'flex con-NEC-tor', 'troub-le-SHOOT-ing'.",
             "Q1. Which connector must be disconnected FIRST after opening a smartphone back cover?\nA) Camera flex\nB) Battery flex connector\nC) Speaker wire\nD) Antenna cable\nAnswer: B - Disconnecting the battery first prevents short circuits while servicing.\n\nQ2. Why should you NEVER puncture or bend a swollen lithium-ion phone battery?\nA) It changes color\nB) Puncturing can trigger thermal runaway, toxic fumes, and fire\nC) It increases capacity\nD) It resets the phone\nAnswer: B - Damaged Li-ion cells pose a severe fire hazard."),
            ("Module 3: Workshop Job Cards, Customer Ethics & Vocational Career Bridge", "4-Step Diagnostic Workflow, Honest Quotation & SkillsContinua Vocational Certification",
             "Professional technicians document every device intake, fault reading, and warranty test on a transparent job card.",
             "1. Follow Inspect → Measure → Isolate → Verify on every repair.\n2. Advance directly into SkillsContinua Tier 1–3 Vocational Trade tracks for full technician certification.",
             "ARTICULATION DRILL: 'pre-VEN-tive MAIN-te-nance', 'war-RAN-ty', 'pro-FES-sion-al-ism'.",
             "Q1. What is the correct sequence for systematic hardware troubleshooting?\nA) Replace parts randomly → Test\nB) Visual Inspection → Measurement → Fault Isolation → Post-Repair Verification\nC) Format drive immediately\nD) Ignore customer symptoms\nAnswer: B - Structured isolation saves time, parts, and customer trust.\n\nQ2. Why should a repair workshop record device serial/IMEI numbers and intake condition on a job card?\nA) To delay repairs\nB) To maintain clear accountability, customer trust, and warranty verification\nC) Only for factories\nD) To avoid testing\nAnswer: B - Job cards protect both the client and the technician."),
        ],
    },,
    {
        "slug": "jss-languages-french-nigerian",
        "title": "JSS 1–3 French & Nigerian Languages (Igbo / Hausa / Yoruba — BECE)",
        "grade_level": "Junior_Secondary",
        "pillar": "JSS 1–3 · Languages & Heritage",
        "hours": 18,
        "desc": "BECE Languages: Conversational French Phonetics & Grammar alongside Nigerian Languages (Igbo, Hausa, Yoruba) Orthography, Tones, Greetings & Proverbs.",
        "guidance": "Model nasal vowels in French and tone marks in Igbo/Yoruba aloud before pair-dialogue drills.",
        "modules": [
            ("Module 1: French Phonetics, Greetings, Numbers & Present Tense Verbs", "Nasal Vowels, Salutations, Days/Months & Regular -ER Verbs (Parler, Étudier)",
             "Clear French pronunciation relies on pure vowels, silent final consonants, and liaison between words.",
             "1. Contrast 'Bonjour' (daytime greeting) with 'Bonsoir' (evening greeting).
2. Conjugate regular -er verbs: je parle, tu parles, il/elle parle, nous parlons, vous parlez, ils/elles parlent.",
             "ARTICULATION DRILL: 'Bon-JOUR, com-MENT al-LEZ-vous? Je par-le fran-ÇAIS et an-GLAIS.'",
             "Q1. Which French verb form correctly completes: 'Nous ___ le français à l'école'?
A) parle
B) parlons
C) parlez
D) parlent
Answer: B - 'Nous' takes the '-ons' ending (parlons).

Q2. What does 'Merci beaucoup' mean in English?
A) Good morning
B) Thank you very much
C) See you tomorrow
D) Excuse me
Answer: B - 'Merci beaucoup' translates to 'Thank you very much'."),
            ("Module 2: Nigerian Languages — Orthography, Tone Marks & Cultural Greetings", "Standard Alphabet (Abịchị / Boko / Abd), High-Low Tones & Respectful Salutations",
             "Nigerian languages are tonal: pitch height (High, Low, Mid) distinguishes word meanings even when spelling looks identical.",
             "1. Compare Igbo 'ákwá' (cry), 'àkwà' (bed), 'àkwá' (egg), and 'ákwà' (cloth).
2. Practice respectful morning/evening greetings in Igbo (Ụtụtụ ọma), Hausa (Ina kwana), and Yoruba (E kaaro).",
             "ARTICULATION DRILL: Pitch high-low tones cleanly: 'á-kwá (cry) vs à-kwà (bed) vs à-kwá (egg) vs á-kwà (cloth).'",
             "Q1. Why are tone marks essential in written Igbo and Yoruba?
A) For decoration only
B) Because pitch differences change the lexical meaning of identically spelled words
C) To replace vowels
D) Only for numbers
Answer: B - Tonal contrast carries core grammatical and lexical meaning.

Q2. Which greeting means 'Good morning' in Igbo?
A) Ka chi fo
B) Ụtụtụ ọma
C) Ndewo
D) Daalụ
Answer: B - 'Ụtụtụ ọma' means 'Good morning'."),
            ("Module 3: Proverbs (Ilu / Karin Magana / Owe), Idioms & Oral Comprehension", "Wisdom Proverbs, Figurative Storytelling & Bilingual Translation",
             "African proverbs compress community wisdom, ethics, and rhetorical persuasion into memorable imagery.",
             "1. Translate traditional proverbs literally first, then explain their moral lesson.
2. Compose short bilingual dialogues introducing family members and school subjects.",
             "ARTICULATION DRILL: 'Onye aghala nwanne ya — Be your brother's and sister's keeper.'",
             "Q1. What role do proverbs play in traditional African discourse?
A) To confuse listeners
B) To illustrate moral wisdom and resolve disputes persuasively
C) To replace numbers
D) To avoid grammar
Answer: B - Proverbs anchor rhetorical wisdom and cultural ethics.

Q2. When translating between French, English, and Nigerian languages, what should come first?
A) Word-for-word guessing
B) Preserving exact intended meaning and cultural register
C) Dropping verbs
D) Ignoring punctuation
Answer: B - Accurate translation conveys meaning and tone naturally."),
        ],
    },
    {
        "slug": "sss-vocational-food-nutrition",
        "title": "SS 1–3 Food, Nutrition & Hospitality Management (WAEC / NECO)",
        "grade_level": "Senior_Secondary",
        "pillar": "SS 1–3 · Home Science & Hospitality",
        "hours": 20,
        "desc": "WAEC/NECO Food & Nutrition: Macronutrients & Micronutrients, Balanced Meal Planning, Food Preservation & Hygiene, and Commercial Catering Economics.",
        "guidance": "Require students to design balanced meal plans for specific groups (toddlers, adolescents, pregnant women, manual workers) and cost recipes accurately.",
        "modules": [
            ("Module 1: Macronutrients, Micronutrients & Deficiency Diseases", "Carbohydrates, Proteins, Fats, Vitamins (A, B-Complex, C, D) & Minerals (Iron, Iodine, Calcium)",
             "Balanced nutrition supplies energy (carbohydrates/fats), tissue-building amino acids (proteins), and metabolic regulators (vitamins and minerals).",
             "1. Link deficiency diseases to missing nutrients: Kwashiorkor (protein), Scurvy (Vitamin C), Rickets (Vitamin D/Calcium), Goiter (Iodine), Anemia (Iron).
2. Compare animal and plant protein sources (soybeans, beans, fish, eggs).",
             "ARTICULATION DRILL: 'kwa-shi-OR-kor', 'car-bo-HY-drates', 'mi-cro-NU-tri-ents'.",
             "Q1. Which nutrient deficiency causes Goiter (enlargement of the thyroid gland)?
A) Vitamin C
B) Iodine
C) Carbohydrate
D) Fat
Answer: B - Iodized salt prevents iodine-deficiency goiter.

Q2. Which food combination provides complementary plant proteins for growing students?
A) Sugar and oil
B) Rice and beans (cereal + legume amino acid pairing)
C) Cassava starch alone
D) Tea and water
Answer: B - Combining cereals and legumes supplies complete essential amino acids."),
            ("Module 2: Food Hygiene, Preservation & Moist/Dry Cooking Methods", "Preventing Cross-Contamination, Boiling/Steaming/Baking & Dehydration/Freezing",
             "Food preservation inhibits microbial growth by removing moisture, lowering temperature, or sealing out oxygen.",
             "1. Separate raw meat boards from ready-to-eat vegetable boards to prevent Salmonella cross-contamination.
2. Compare nutrient retention in steaming versus prolonged boiling.",
             "ARTICULATION DRILL: 'pas-teur-i-ZA-tion', 'cross-con-tam-i-NA-tion', 'de-hy-DRA-tion'.",
             "Q1. Why does steaming retain more water-soluble vitamins (B and C) than boiling?
A) Steam is colder than ice
B) Food does not sit submerged in cooking water where vitamins leach out
C) Steam adds salt
D) Boiling destroys pans
Answer: B - Minimal water contact prevents leaching of B and C vitamins.

Q2. How does sun-drying or dehydration preserve grains, fish, and vegetables?
A) By adding water
B) By lowering moisture content below the level required for bacteria and mold to grow
C) By freezing starch
D) By increasing sugar
Answer: B - Microorganisms require moisture to multiply."),
            ("Module 3: Meal Planning, Portion Costing & Catering Entrepreneurship", "Menu Design for Vulnerable Groups, Recipe Costing & Profit Margin Pricing",
             "Commercial catering turns culinary skill into sustainable income through portion control, ingredient costing, and hygienic packaging.",
             "1. Calculate total ingredient cost per batch and divide by yield portions for unit cost.
2. Apply a target markup to cover fuel, packaging, labor, and net profit.",
             "ARTICULATION DRILL: 'por-TION con-TROL', 're-CIPE COST-ing', 'hos-pi-TAL-i-ty'.",
             "Q1. A batch of 20 meat pies costs ₦6,000 in ingredients, fuel, and packaging. What is the unit production cost per pie?
A) ₦200
B) ₦300
C) ₦400
D) ₦600
Answer: B - ₦6,000 ÷ 20 pies = ₦300 per pie.

Q2. Why must pregnant and lactating mothers receive increased iron, folic acid, and protein?
A) To reduce water intake
B) To support fetal tissue growth, maternal blood volume expansion, and milk production
C) To avoid vegetables
D) Only for flavor
Answer: B - Maternal and fetal development markedly increase micronutrient and protein demands."),
        ],
    },
]
    help = "Seeds the complete 34-subject NERDC / WAEC / NECO / IGCSE School Curriculum Suite across Primary, JSS 1-3, and SS 1-3."

    @transaction.atomic
    def handle(self, *args, **options):
        # Remove earlier bundled 10 placeholder school slugs so only the complete 34 syllabus subjects exist
        legacy_slugs = [
            "primary-numeracy-logic",
            "primary-english-articulation",
            "jss-basic-science-lab",
            "jss-digital-coding-logic",
            "sss-applied-physics-solar",
            "sss-entrepreneurship-career",
            "sss-arts-literature-government-rhetoric",
            "sss-commercial-accounting-commerce-ledgers",
            "sss-technical-drawing-applied-mechanics",
            "sss-trade-vocational-solar-ict-craft-bridge",
        ]
        # Keep jss-basic-science-lab and jss-digital-coding-logic since they are upgraded in-place below
        to_delete = [s for s in legacy_slugs if s not in ("jss-basic-science-lab", "jss-digital-coding-logic")]
        deleted_count, _ = PedagogicCourse.objects.filter(slug__in=to_delete).delete()

        created_courses = 0
        created_lessons = 0

        valid_course_fields = {f.name for f in PedagogicCourse._meta.fields}
        valid_module_fields = {f.name for f in PedagogicModule._meta.fields}
        valid_lesson_fields = {f.name for f in PedagogicLesson._meta.fields}

        for idx, item in enumerate(SCHOOL_SUBJECTS, start=1):
            raw_defaults = {
                "title": item["title"],
                "grade_level": item["grade_level"],
                "pillar": item["pillar"],
                "estimated_hours": item["hours"],
                "duration_hours": item["hours"],
                "hours": item["hours"],
                "is_free_tier": (idx % 3 == 1),
                "description": item["desc"],
                "guardian_guidance_notes": item["guidance"],
                "tools_used": "NERDC/WAEC/IGCSE Syllabus Maps, SVG Diagrams, 7-Language Audio Studio, Articulation Drills & Self-Grading Quizzes",
                "recommended_tools": "NERDC/WAEC/IGCSE Syllabus Maps, SVG Diagrams, 7-Language Audio Studio, Articulation Drills & Self-Grading Quizzes",
                "credential_awarded": f"SkillsContinua Verified Competency: {item['title']}",
            }
            course_defaults = {k: v for k, v in raw_defaults.items() if k in valid_course_fields}
            course, c_created = PedagogicCourse.objects.update_or_create(
                slug=item["slug"],
                defaults=course_defaults,
            )
            if c_created:
                created_courses += 1

            # Replace modules cleanly so every subject has its exact 3 syllabus modules & 3 lessons
            course.modules.all().delete()
            for m_order, (m_title, m_topics, m_expl, m_steps, m_art, m_quiz) in enumerate(item["modules"], start=1):
                mod_data = {
                    k: v for k, v in {
                        "course": course,
                        "order": m_order,
                        "title": m_title,
                        "description": f"Official Syllabus Topics: {m_topics}",
                    }.items() if k in valid_module_fields
                }
                mod = PedagogicModule.objects.create(**mod_data)

                lesson_data = {
                    k: v for k, v in {
                        "module": mod,
                        "order": 1,
                        "title": f"{m_title} — Core Concepts, Articulation & Exam Mastery",
                        "estimated_minutes": 30,
                        "duration_minutes": 30,
                        "is_free_preview": (m_order == 1),
                        "learning_objectives": f"• Master syllabus topics: {m_topics}.\n• Articulate key examination terms accurately.\n• Solve WAEC/NECO/BECE/IGCSE-style checkpoint questions.",
                        "why_it_matters": "Directly aligned with official national and international school examination syllabi.",
                        "core_explanation": m_expl,
                        "step_by_step_guide": m_steps,
                        "real_life_scenario": f"Applied in classroom practicals, termly school exams, and external board papers ({item['pillar']}).",
                        "practice_activity": "Complete the Articulation & Oral Retention Drill aloud and achieve 100% on the self-grading appraisal quiz.",
                        "interactive_activity_hint": m_art,
                        "checkpoint_questions": m_quiz,
                    }.items() if k in valid_lesson_fields
                }
                PedagogicLesson.objects.create(**lesson_data)
                created_lessons += 1

        total_courses = PedagogicCourse.objects.count()
        total_lessons = PedagogicLesson.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded Complete 34-Subject School Syllabus Suite (cleaned {deleted_count} legacy entries; +{created_courses} new courses, {created_lessons} syllabus lessons; {total_courses} total Pedagogy courses, {total_lessons} total lessons)."
            )
        )
