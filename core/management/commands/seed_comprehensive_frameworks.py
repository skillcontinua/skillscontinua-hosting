from django.core.management.base import BaseCommand
from pedagogy.models import PedagogicCourse, PedagogicModule, PedagogicLesson
from andragogy.models import AndragogicCourse, AndragogicModule, AndragogicLesson
from heutagogy.models import HeutagogicCourse, HeutagogicModule, HeutagogicLesson
from cybergogy.models import CybergogicCourse, CybergogicModule, CybergogicLesson


CURRICULUM = {
    "pedagogy": {
        "models": (PedagogicCourse, PedagogicModule, PedagogicLesson),
        "pillar": "Education",
        "extra_field": "interactive_activity_hint",
        "cards": [
            {
                "slug": "pedagogy-card-1-foundations",
                "title": "Card 1: Cognitive Scaffolding, Micro-Sequencing & Clarity",
                "tier": "tier_1",
                "is_free": True,
                "credential": "Pedagogy Tier 1 Foundation Record",
                "desc": "Master how the human brain encodes new knowledge: cognitive load management, micro-step sequencing, dual-coding visuals, and jargon-free explanation.",
                "modules": [
                    ("Module 1.1: Cognitive Load & Mental Architecture", [
                        ("Working Memory Limits & Chunking Complex Ideas", "Why learners freeze when given too many variables at once, and how to group concepts into 3-to-4 item mental chunks.", "Group steps into named clusters, introduce one variable at a time, and anchor every abstract rule to a concrete physical object before adding exceptions."),
                        ("Prerequisite Mapping & Eliminating Hidden Knowledge Gaps", "Most learner failure happens not at the current lesson, but from an unverified assumption three steps earlier.", "Audit every lesson backward from the target skill, list every implicit prerequisite, and run a 2-minute diagnostic check before advancing."),
                        ("Dual Coding: Pairing Structured Visuals with Verbal Rules", "Combining spatial diagrams with concise verbal steps doubles long-term memory recall under real-time pressure.", "Draw the system boundary first, label inputs and outputs clearly, and narrate the flow in active cause-and-effect sentences."),
                    ]),
                    ("Module 1.2: Precision Explanation & Analogies", [
                        ("The Concrete-to-Abstract Explanation Bridge", "Starting with formal definitions alienates beginners; starting with a lived everyday mechanism builds instant intuition.", "Present a relatable physical analogy, map each part to the technical concept, and explicitly state where the analogy stops."),
                        ("Replacing Passive Definitions with Decision Rules", "Learners do not need encyclopedia prose; they need 'If X happens, do Y because Z' rules they can execute in real time.", "Rewrite every conceptual paragraph into a clear condition-action-reason rule tested against two contrasting examples."),
                        ("Eliminating Ambiguity & Jargon Bottlenecks", "Unexplained specialist vocabulary breaks comprehension momentum and erodes learner confidence.", "Define every technical term on first use in plain language, reinforce it in context, and verify the learner can restate it accurately."),
                    ]),
                    ("Module 1.3: Formative Checkpoints & Retention Loops", [
                        ("Micro-Checkpoints Every 7 Minutes of Instruction", "Passive listening creates an illusion of competence that collapses during real execution.", "Pause after every core mechanism to ask a targeted application question requiring the learner to predict an outcome."),
                        ("Spaced Retrieval & Cumulative Review Drills", "Memory strengthens when learners actively pull information from memory at expanding intervals.", "Open every session with a 3-question rapid recall drill covering lessons from 1 day, 7 days, and 30 days prior."),
                        ("Card 1 Capstone: Designing a Zero-Confusion Micro-Lesson", "Synthesize cognitive chunking, dual coding, and active checkpoints into a complete 20-minute teaching unit.", "Deliver a structured micro-lesson to a peer or test group, measure recall accuracy, and refine every point of hesitation."),
                    ]),
                ],
            },
            {
                "slug": "pedagogy-card-2-engagement",
                "title": "Card 2: Active Facilitation, Socratic Inquiry & Error Correction",
                "tier": "tier_2",
                "is_free": False,
                "credential": "Pedagogy Tier 2 Applied Facilitation Certificate",
                "desc": "Transform passive audiences into active problem-solvers through Socratic questioning, psychological safety, and real-time diagnostic feedback.",
                "modules": [
                    ("Module 2.1: Socratic Questioning & Guided Discovery", [
                        ("Asking Diagnostic Questions That Reveal Mental Models", "Yes/no questions hide misunderstanding; 'why' and 'what-if' prompts expose how a learner actually reasons.", "Replace 'Do you understand?' with 'Walk me through what happens next if this input doubles.'"),
                        ("Structured Think-Pair-Share & Peer Teaching Protocols", "Articulating a concept to a peer forces the brain to organize scattered thoughts into coherent mastery.", "Give 60 seconds of silent individual prep, 2 minutes of structured partner explanation, and 1 minute of synthesis."),
                        ("Managing Silence & Productive Struggle Without Rescuing", "Jumping in too fast robs learners of the neural effort required to build independent problem-solving confidence.", "Hold a 5-second wait time after asking a question and offer a structural hint rather than giving away the answer."),
                    ]),
                    ("Module 2.2: Error Analysis & Constructive Feedback", [
                        ("Separating Conceptual Misunderstandings from Execution Slips", "Treating a deep mental-model flaw like a careless typo guarantees the error will repeat under stress.", "Inspect the learner's intermediate steps to classify whether the flaw is conceptual, procedural, or attentional."),
                        ("Correcting Errors While Preserving Learner Dignity & Momentum", "Public humiliation triggers defensive shutdown; calm, analytical error framing builds resilience.", "Validate the accurate part of the attempt first, isolate the exact divergence point, and guide the learner to self-correct."),
                        ("Worked-Example Fading: From Full Guidance to Solo Execution", "Gradually removing scaffolding steps prevents dependency while ensuring high success rates.", "Present a fully solved example, then one with the final step missing, then half-solved, until the learner executes solo."),
                    ]),
                    ("Module 2.3: Multi-Level Group Dynamics & Pacing", [
                        ("Differentiating Instruction Without Slowing Advanced Learners", "Mixed-ability cohorts fail when taught strictly to the middle.", "Provide a core baseline task for all learners plus tiered extension challenges for rapid finishers."),
                        ("Energy Management, Attention Resets & Transitions", "Human sustained focus decays predictably; deliberate state changes keep retention high across long sessions.", "Alternate 12 minutes of focused explanation with 5 minutes of hands-on manipulation or peer verification."),
                        ("Card 2 Capstone: Live Facilitation & Diagnostic Coaching Simulation", "Handle realistic classroom or workshop disruptions, misconceptions, and pacing bottlenecks smoothly.", "Facilitate a 30-minute live problem-solving session and document three diagnostic interventions that improved learner output."),
                    ]),
                ],
            },
            {
                "slug": "pedagogy-card-3-assessment",
                "title": "Card 3: Mastery Rubrics, Competency Verification & Remediation",
                "tier": "tier_3",
                "is_free": False,
                "credential": "Pedagogy Tier 3 Assessment & Remediation Certificate",
                "desc": "Build objective, tamper-proof competency assessments and rapid remediation pipelines so every certified learner performs reliably in the field.",
                "modules": [
                    ("Module 3.1: Designing Objective Mastery Rubrics", [
                        ("Translating Vague Goals into Observable Performance Criteria", "If two evaluators grade the same work differently, the rubric is broken.", "Define explicit observable behaviors, tolerances, and pass/fail thresholds for every skill level."),
                        ("Scenario-Based Practical Exams vs. Rote Memorization Tests", "Multiple-choice trivia cannot verify whether a practitioner can perform safely under real-world pressure.", "Design timed practical scenarios with realistic constraints, partial information, and mandatory safety checks."),
                        ("Calibrating Difficulty & Eliminating Trick Questions", "Fair assessments test genuine domain mastery rather than reading-comprehension traps.", "Review every prompt against the stated learning objectives and verify that domain experts answer consistently."),
                    ]),
                    ("Module 3.2: Rapid Remediation & Mastery Loops", [
                        ("Diagnosing Cohort-Wide Bottlenecks from Assessment Data", "When 40% of learners miss the same checkpoint, the curriculum—not the cohort—needs immediate repair.", "Analyze item-level failure patterns to pinpoint unclear instructions or missing prerequisite drills."),
                        ("Targeted Micro-Remediation Without Repeating Entire Modules", "Forcing learners to redo what they already know wastes time and kills motivation.", "Route learners directly to a focused 10-minute targeted drill addressing their specific weak sub-skill."),
                        ("Building Learner Self-Assessment & Metacognitive Accuracy", "True professionals know when their work is ready and when it needs another check.", "Require learners to score their own work against the rubric before submitting for evaluator review."),
                    ]),
                    ("Module 3.3: Credential Integrity & Portfolio Evidence", [
                        ("Structuring Verifiable Evidence Portfolios", "Employers and clients trust credentials backed by concrete artifacts and auditable outcomes.", "Require every graduate to compile three verified work samples with timestamps and rubric scores."),
                        ("Preventing Credential Inflation & Maintaining High Standards", "A certificate only holds lifelong value if passing requires genuine, demonstrated competence.", "Enforce non-negotiable mastery gates on core safety and execution checkpoints."),
                        ("Card 3 Capstone: Complete Assessment & Remediation Blueprint", "Architect a full end-to-end evaluation system for a vocational or academic course.", "Produce a complete rubric set, practical exam scenario, and remediation decision tree."),
                    ]),
                ],
            },
            {
                "slug": "pedagogy-card-4-architecture",
                "title": "Card 4: Curriculum Architecture, Multilingual Delivery & Mentorship",
                "tier": "tier_3",
                "is_free": False,
                "credential": "Pedagogy Master Architect & Educator Credential",
                "desc": "Lead large-scale curriculum design, multilingual localization, instructor mentorship, and lifelong institutional quality.",
                "modules": [
                    ("Module 4.1: End-to-End Curriculum Engineering", [
                        ("Backward Design from Real-World Job & Life Outcomes", "Every module must justify its existence by directly serving a real-world task the graduate will face.", "Map industry or life competencies first, then derive modules, lessons, and practice drills strictly in service of those outcomes."),
                        ("Spiral Curriculum Sequencing Across Beginner to Master Tiers", "Revisiting core principles at increasing levels of complexity builds unshakeable intuition.", "Design Tier 1 for safe guided execution, Tier 2 for independent troubleshooting, and Tier 3 for system architecture."),
                        ("Standardizing Lesson Templates for Scale & Consistency", "Predictable structure reduces learner friction and lets instructors focus on depth rather than formatting.", "Enforce uniform objectives, rationale, step-by-step guides, safety traps, scenarios, and checkpoints across every unit."),
                    ]),
                    ("Module 4.2: Multilingual & Cross-Cultural Instructional Design", [
                        ("Writing Source Content That Translates Cleanly Across Languages", "Idioms and convoluted syntax break when localized across English, French, Spanish, Portuguese, Swahili, Arabic, and Igbo.", "Write clear, direct active sentences and pair technical terms with universal operational descriptions."),
                        ("Audio-First & Low-Bandwidth Accessibility Design", "Learners studying on mobile devices or during commutes rely heavily on crystal-clear spoken narration.", "Structure text with crisp cadence and auditory signposts so audio narration is effortless to follow."),
                        ("Cultural Contextualization of Examples & Case Studies", "Learners engage deeply when scenarios reflect their actual economic, social, and operational environment.", "Adapt names, currencies, regulatory contexts, and market constraints to resonate authentically with local learners."),
                    ]),
                    ("Module 4.3: Training Trainers & Institutional Quality", [
                        ("Coaching New Instructors Through Observation & Calibration", "Scaling an academy requires multiplying great teaching habits across every facilitator.", "Use structured peer-observation scorecards focused on clarity, wait time, and error-correction quality."),
                        ("Longitudinal Graduate Tracking & Curriculum Evolution", "A living curriculum evolves continuously based on how graduates perform 6 and 12 months later.", "Collect structured feedback from alumni and employers to update scenarios and tools annually."),
                        ("Card 4 Capstone: Institutional Master Curriculum Defense", "Present and defend a complete multi-tier curriculum architecture ready for global deployment.", "Submit a full 4-card curriculum blueprint with localization notes, assessment rubrics, and instructor onboarding guide."),
                    ]),
                ],
            },
        ],
    },
    "andragogy": {
        "models": (AndragogicCourse, AndragogicModule, AndragogicLesson),
        "pillar": "Business",
        "extra_field": "local_market_application",
        "cards": [
            {
                "slug": "andragogy-card-1-adult-roi",
                "title": "Card 1: Adult Skill Transfer, Time-Boxed ROI & Market Discovery",
                "tier": "tier_1",
                "is_free": True,
                "credential": "Andragogy Tier 1 Foundation Record",
                "desc": "Built for busy adults: convert existing life experience into rapid income-generating skills through problem-centered execution and real market validation.",
                "modules": [
                    ("Module 1.1: Adult Learning Psychology & Immediate Relevance", [
                        ("Leveraging Prior Experience as an Acceleration Engine", "Adults are not blank slates; connecting new frameworks to what you already know cuts learning time in half.", "Audit your existing work and life skills, identify transferable patterns, and map them onto your new target domain."),
                        ("The 45-Minute Daily Deep-Work Protocol for Working Adults", "Waiting for 'free weekends' guarantees stagnation; focused daily sprints compound rapidly.", "Block a protected 45-minute daily execution window with zero notifications and a single concrete deliverable."),
                        ("Outcome-First Filtering: Separating Revenue Skills from Busywork", "Not all effort produces value; adults must prioritize skills that directly solve urgent market problems.", "Rank potential skills by market demand, speed to first paid deliverable, and repeatability."),
                    ]),
                    ("Module 1.2: Real-World Market & Customer Discovery", [
                        ("Identifying Painful, Urgent Problems People Gladly Pay to Solve", "Customers buy relief from urgent pain, risk, or lost time—never abstract features.", "Interview 10 real prospects using non-leading questions to uncover their costliest recurring bottlenecks."),
                        ("Validating Demand Before Investing Heavy Capital", "Building in isolation wastes scarce savings; small pre-commitments prove real willingness to pay.", "Test your offer with a clear one-page value proposition and secure pilot commitments before scaling expenses."),
                        ("Positioning Your Expertise with Clarity & Trust", "When buyers cannot judge technical quality upfront, clarity, professionalism, and proof win the contract.", "Craft a crisp positioning statement detailing who you serve, the exact result you deliver, and how you verify quality."),
                    ]),
                    ("Module 1.3: Rapid Execution & Portfolio Proof", [
                        ("Building Verifiable Proof-of-Work in 14 Days", "A documented real-world case study persuades skeptics faster than a stack of unverified claims.", "Complete two end-to-end diagnostic or execution projects and document the before-and-after metrics."),
                        ("Overcoming Impostor Syndrome Through Preparation Checklists", "Confidence comes from having a tested checklist when facing high-stakes client situations.", "Build a personal pre-engagement checklist covering discovery, diagnostics, pricing, and delivery verification."),
                        ("Card 1 Capstone: Market-Validated Action Plan", "Deliver a complete 30-day execution roadmap backed by real customer discovery insights.", "Present your validated problem statement, target customer profile, and initial service offer."),
                    ]),
                ],
            },
            {
                "slug": "andragogy-card-2-venture-ops",
                "title": "Card 2: Unit Economics, Pricing Strategy & Cash-Flow Control",
                "tier": "tier_2",
                "is_free": False,
                "credential": "Andragogy Tier 2 Venture Operations Certificate",
                "desc": "Protect your margins and keep your business solvent: master true unit economics, value-based pricing, working capital discipline, and financial record-keeping.",
                "modules": [
                    ("Module 2.1: Unit Economics & True Cost Accounting", [
                        ("Calculating Direct COGS, Hidden Overhead & Owner Labor", "Underpricing because you forgot consumables, transport, or your own hours turns busyness into bankruptcy.", "Itemize every direct material, transaction fee, overhead allocation, and labor hour per unit sold."),
                        ("Break-Even Analysis & Contribution Margin Protection", "Knowing your exact break-even volume gives you calm control during slow market weeks.", "Calculate contribution margin per job and determine the exact monthly volume required to cover all fixed obligations."),
                        ("Separating Business Cash from Personal Spending", "Commingled accounts blind you to whether your venture is actually profitable or slowly bleeding cash.", "Maintain dedicated business ledgers, pay yourself a fixed structured draw, and reconcile weekly."),
                    ]),
                    ("Module 2.2: Value-Based Pricing & Packaging", [
                        ("Escaping Commodity Price Wars Through Tiered Offers", "Competing solely on lowest price attracts difficult clients and destroys sustainability.", "Structure Good / Better / Best packages anchored on speed, warranty, and measurable outcome certainty."),
                        ("Handling Price Objections Without Desperate Discounting", "Reflexive discounting trains clients to stall and erodes perceived quality.", "Hold your price firm while adjusting scope, payment milestones, or delivery timeline to fit client budgets."),
                        ("Structuring Milestone Deposits & Receivables Discipline", "Revenue on paper means nothing if unpaid invoices starve your daily operations.", "Require upfront mobilization deposits, tie tranches to verifiable milestones, and enforce clear payment terms."),
                    ]),
                    ("Module 2.3: Financial Controls & Risk Buffers", [
                        ("Building a 90-Day Operating Reserve & Currency Hedge", "Unexpected equipment failure or currency swings wipe out unprepared operators.", "Allocate a fixed percentage of every gross receipt into an untouched reserve account before discretionary spending."),
                        ("Weekly 20-Minute Financial Pulse Check", "Catching margin drift in week two prevents a crisis in month six.", "Review cash collected, receivables aging, gross margin, and top three expenses every Friday."),
                        ("Card 2 Capstone: Complete Venture Financial & Pricing Model", "Build a stress-tested unit economics and tiered pricing sheet for a real venture.", "Demonstrate positive net margins under both baseline and 25%-cost-inflation scenarios."),
                    ]),
                ],
            },
            {
                "slug": "andragogy-card-3-sop-retention",
                "title": "Card 3: Standard Operating Procedures, Quality & Client Retention",
                "tier": "tier_3",
                "is_free": False,
                "credential": "Andragogy Tier 3 Operations & Quality Certificate",
                "desc": "Deliver consistent excellence every single time: engineer repeatable SOPs, prevent costly rework, and turn satisfied buyers into vocal referral advocates.",
                "modules": [
                    ("Module 3.1: Engineering Repeatable SOPs", [
                        ("Documenting Core Workflows So Quality Never Depends on Mood", "Consistency builds institutional reputation; documented checklists eliminate preventable mistakes.", "Write step-by-step SOPs with clear inputs, tools, quality checks, and escalation triggers."),
                        ("Eliminating Bottlenecks & Rework in Service Delivery", "Fixing mistakes twice costs double the labor and half the client trust.", "Insert mandatory pre-handover quality inspections before any deliverable reaches the customer."),
                        ("Vendor & Supply-Chain Reliability Management", "A single unreliable supplier can stall your entire delivery pipeline.", "Qualify primary and backup suppliers, maintain minimum buffer stock, and log delivery lead times."),
                    ]),
                    ("Module 3.2: Customer Experience & Referral Engines", [
                        ("Proactive Communication That Eliminates Client Anxiety", "Silence makes clients assume the worst; structured progress updates build deep trust.", "Send scheduled milestone updates with visual proof of progress before the client has to ask."),
                        ("Turning Service Recovery into Lifelong Loyalty", "How you handle a rare mistake determines whether a client leaves forever or refers five peers.", "Acknowledge issues immediately, take full ownership, deploy a rapid fix, and confirm satisfaction."),
                        ("Systematic Referral & Testimonial Capture", "Happy clients gladly recommend you when asked at the exact moment of peak satisfaction.", "Request a specific testimonial and two warm introductions immediately upon successful project handover."),
                    ]),
                    ("Module 3.3: Team Onboarding & Accountability", [
                        ("Hiring & Onboarding Technicians or Associates with Clear Scorecards", "Vague expectations breed frustration; clear role scorecards align effort from day one.", "Define three measurable weekly KPIs and conduct structured 30-day onboarding check-ins."),
                        ("Delegating Execution While Retaining Quality Visibility", "True growth happens when you inspect results via clear dashboards rather than micromanaging every motion.", "Use daily status logs and spot-check audits to verify quality across your team."),
                        ("Card 3 Capstone: Complete Operations & Referral Playbook", "Assemble an end-to-end SOP manual, quality checklist, and referral workflow.", "Test your SOP by having a peer execute a core workflow cleanly using only your documentation."),
                    ]),
                ],
            },
            {
                "slug": "andragogy-card-4-leadership",
                "title": "Card 4: B2B Proposals, Negotiation & Sustainable Enterprise Scale",
                "tier": "tier_3",
                "is_free": False,
                "credential": "Andragogy Master Venture & Leadership Credential",
                "desc": "Win institutional contracts, negotiate win-win terms, protect intellectual property, and scale sustainably across regional and international markets.",
                "modules": [
                    ("Module 4.1: Winning Institutional & B2B Proposals", [
                        ("Structuring Executive Proposals That Speak to Decision-Makers", "Institutional buyers care about risk mitigation, compliance, ROI, and reliable timelines.", "Lead with executive summary, quantified business impact, implementation roadmap, and verifiable credentials."),
                        ("Scope Definition & Change-Order Protection", "Unbounded scope creep quietly destroys profitability on large contracts.", "Define explicit deliverables, exclusions, revision limits, and paid change-order procedures in every agreement."),
                        ("Presenting & Defending Your Proposal Under Scrutiny", "Calm, evidence-backed answers during Q&A separate true professionals from amateurs.", "Prepare concise data-backed responses to the top five technical and commercial objections."),
                    ]),
                    ("Module 4.2: Principled Negotiation & Contract Discipline", [
                        ("Preparing BATNA, Walk-Away Floors & Value Trades", "Entering a negotiation without a clear walk-away threshold invites bad deals.", "Define your target, reservation point, and non-cash variables you can trade before sitting at the table."),
                        ("Essential Contract Clauses Every Operator Must Verify", "Clear written agreements prevent misunderstandings before they turn into costly disputes.", "Verify payment schedules, acceptance criteria, liability caps, confidentiality, and dispute resolution clauses."),
                        ("Building Strategic Partnerships & Distribution Alliances", "Partnering with complementary businesses unlocks customer trust at a fraction of cold acquisition cost.", "Structure transparent revenue-share or co-delivery agreements with clear quality standards."),
                    ]),
                    ("Module 4.3: Long-Term Governance & Legacy Building", [
                        ("Reinvesting Profits for Compounding Capability", "Sustainable enterprises reinvest systematically into better tools, talent, and intellectual assets.", "Allocate annual surplus across core infrastructure, R&D, and team upskilling."),
                        ("Ethical Leadership & Community Value Creation", "Long-term market dominance rests on uncompromising integrity and genuine value delivered to every stakeholder.", "Establish clear ethical standards for pricing transparency, safety, and credential honesty."),
                        ("Card 4 Capstone: Institutional Growth & Contract Strategy Defense", "Present a complete B2B expansion plan, contract framework, and 12-month financial projection.", "Defend your risk controls, unit economics, and quality governance before a review panel."),
                    ]),
                ],
            },
        ],
    },
    "heutagogy": {
        "models": (HeutagogicCourse, HeutagogicModule, HeutagogicLesson),
        "pillar": "Research",
        "extra_field": "self_directed_research_prompt",
        "cards": [
            {
                "slug": "heutagogy-card-1-self-direction",
                "title": "Card 1: First-Principles Inquiry & Double-Loop Reflection",
                "tier": "tier_1",
                "is_free": True,
                "credential": "Heutagogy Tier 1 Foundation Record",
                "desc": "Move beyond following instructions to mastering how you learn: design personal learning contracts, strip problems to first principles, and audit your own mental models.",
                "modules": [
                    ("Module 1.1: Autonomous Learning Contracts", [
                        ("Defining Self-Determined Capability Goals", "Competency proves you can repeat a known task; capability proves you can solve novel problems in unfamiliar environments.", "Draft a personal learning contract specifying your target capability, evidence artifacts, and self-evaluation criteria."),
                        ("Mapping Unknown Unknowns in a New Domain", "Beginners fail because they do not yet know what questions matter most.", "Survey three foundational sources to build a concept map of core variables, constraints, and open debates."),
                        ("Designing Personal Feedback Loops Without External Supervision", "Self-determined learners engineer objective reality checks so they never mistake comfort for mastery.", "Establish weekly external benchmarks, peer critiques, or empirical tests for every self-directed goal."),
                    ]),
                    ("Module 1.2: First-Principles Decomposition", [
                        ("Separating Fundamental Laws from Inherited Conventions", "Copying industry habits blindly locks you into everyone else's limitations.", "List every assumption in a current workflow, ask 'Is this physically/logically necessary?', and rebuild from proven truths."),
                        ("Root-Cause Analysis Using Five-Whys & Fault Trees", "Treating surface symptoms guarantees recurring systemic failures.", "Trace a complex failure backward across technical, human, and process layers until you reach an actionable root cause."),
                        ("Cross-Domain Analogical Transfer", "Breakthrough solutions often come from importing a proven mechanism from an adjacent field.", "Identify a structural bottleneck and analyze how biology, engineering, or logistics solves the exact same pattern."),
                    ]),
                    ("Module 1.3: Double-Loop Reflection & Metacognition", [
                        ("Single-Loop Fixing vs. Double-Loop Assumption Revision", "Single-loop learning adjusts actions; double-loop learning questions the underlying goal or rule that caused the error.", "After any setback, document both the immediate tactical fix and the flawed assumption that allowed the situation to arise."),
                        ("Maintaining an Intellectual Decision Journal", "Recording predictions and reasoning before outcomes are known eliminates hindsight bias.", "Log major decisions with expected outcomes, confidence levels, and 30-day post-mortem reviews."),
                        ("Card 1 Capstone: First-Principles Domain Deconstruction", "Deconstruct a complex real-world system from scratch and propose an improved architecture.", "Submit a structured first-principles analysis backed by a 30-day self-directed learning contract."),
                    ]),
                ],
            },
            {
                "slug": "heutagogy-card-2-synthesis",
                "title": "Card 2: Primary Evidence Evaluation & Knowledge Synthesis",
                "tier": "tier_2",
                "is_free": False,
                "credential": "Heutagogy Tier 2 Research & Synthesis Certificate",
                "desc": "Cut through noise and misinformation: evaluate primary evidence, detect statistical and cognitive bias, and synthesize durable knowledge repositories.",
                "modules": [
                    ("Module 2.1: Evaluating Primary Evidence & Source Integrity", [
                        ("Tracing Claims Back to Primary Data & Methodology", "Secondary summaries routinely distort sample sizes, boundary conditions, and causality.", "Locate original datasets or primary specifications and inspect sample selection, controls, and measurement error."),
                        ("Detecting Correlation Fallacies, Survivorship Bias & Confounders", "Seeing only the winners or mistaking coincidence for causation leads to catastrophic decisions.", "Ask 'What data is missing from this sample?' and test alternative explanations before accepting any conclusion."),
                        ("Quantifying Uncertainty & Confidence Intervals", "Mature thinkers express conclusions as calibrated probabilities rather than reckless absolutes.", "State explicit assumptions, sensitivity ranges, and conditions that would falsify your hypothesis."),
                    ]),
                    ("Module 2.2: Building Living Knowledge Repositories", [
                        ("Atomic Note-Taking & Bidirectional Concept Linking", "Passive highlighting produces dead archives; atomic notes linked by ideas generate original insights.", "Capture one self-contained idea per note in your own words and link it to supporting and contradicting concepts."),
                        ("Synthesizing Conflicting Frameworks into Unified Models", "When two experts disagree, each often holds a partial truth valid under specific boundary conditions.", "Build a comparison matrix mapping where each framework excels, where it fails, and how they integrate."),
                        ("Distilling Complex Research into Actionable Field Briefs", "True mastery is proven when you can explain deep research clearly to a practitioner on the ground.", "Condense a multi-source investigation into a 2-page operational brief with clear decision rules."),
                    ]),
                    ("Module 2.3: Collaborative Inquiry & Peer Critique", [
                        ("Running Steel-Man Debates to Stress-Test Ideas", "Attacking a weak caricature of an opposing view teaches you nothing.", "Articulate the strongest possible version of the counter-argument before defending your thesis."),
                        ("Constructive Peer Review Protocols", "Rigorous, respectful critique elevates the entire learning community.", "Evaluate peer work against explicit evidence standards, separating logical critique from personal judgment."),
                        ("Card 2 Capstone: Multi-Source Evidence Synthesis Dossier", "Investigate an unresolved real-world problem and synthesize primary evidence into an actionable framework.", "Produce a cited synthesis report with explicit boundary conditions and falsification criteria."),
                    ]),
                ],
            },
            {
                "slug": "heutagogy-card-3-experimentation",
                "title": "Card 3: Autonomous Problem Scoping & Field Experimentation",
                "tier": "tier_3",
                "is_free": False,
                "credential": "Heutagogy Tier 3 Applied Innovation Certificate",
                "desc": "Navigate messy, ill-defined real-world environments: frame ambiguous challenges, run safe low-cost field experiments, and iterate rapidly from empirical feedback.",
                "modules": [
                    ("Module 3.1: Framing Ill-Defined Real-World Problems", [
                        ("Turning Vague Symptoms into Testable Problem Statements", "Real life rarely hands you neat textbook equations; problem framing is half the breakthrough.", "Map stakeholders, resource constraints, root bottlenecks, and measurable success metrics."),
                        ("Constraint-Driven Creativity & Resourcefulness", "Scarcity forces sharper engineering than unlimited budgets.", "Design two viable solutions using only locally available tools, materials, and open standards."),
                        ("Ethical & Safety Impact Assessment Before Field Deployment", "Autonomous capability carries direct responsibility for human safety and unintended consequences.", "Run a pre-mortem identifying potential failure modes, environmental impacts, and safeguard protocols."),
                    ]),
                    ("Module 3.2: Safe-to-Fail Field Experiments", [
                        ("Designing Minimum Viable Prototypes for Rapid Learning", "Test core assumptions in days rather than months by isolating the riskiest variable first.", "Build a low-cost functional prototype focused strictly on validating your primary technical or behavioral hypothesis."),
                        ("Controlling Variables & Logging Empirical Field Data", "Without clean measurements, iteration degenerates into guesswork.", "Define baseline metrics, log environmental conditions, and record exact outcomes for every test cycle."),
                        ("Pivoting vs. Persevering Based on Empirical Signals", "Know when to refine parameters and when to abandon a flawed approach cleanly.", "Set pre-committed pass/fail thresholds prior to running each experiment."),
                    ]),
                    ("Module 3.3: Systems Integration & Resilience", [
                        ("Designing for Graceful Degradation Under Real-World Stress", "Field environments bring power drops, network loss, and human error.", "Engineer fallback modes and manual overrides so core functions survive partial component failure."),
                        ("Documenting Reproducible Field Protocols", "An innovation becomes a lasting asset when others can replicate it reliably.", "Publish clear schematics, bill of materials, calibration steps, and troubleshooting guides."),
                        ("Card 3 Capstone: Validated Field Prototype & Empirical Report", "Deploy a working prototype in a real environment and document iterative test results.", "Submit field logs, failure-mode adjustments, and verified performance metrics."),
                    ]),
                ],
            },
            {
                "slug": "heutagogy-card-4-capstone",
                "title": "Card 4: Open Innovation Capstones & Peer-Defended Systems",
                "tier": "tier_3",
                "is_free": False,
                "credential": "Heutagogy Master Innovator & Capability Credential",
                "desc": "Demonstrate complete self-determined mastery: architect, build, test, and publicly defend an original real-world system that creates lasting value.",
                "modules": [
                    ("Module 4.1: Original Capstone Architecture", [
                        ("Selecting a High-Impact Real-World Capstone Challenge", "Choose a problem whose solution genuinely improves lives, productivity, or knowledge access.", "Define problem scope, target beneficiaries, technical architecture, and verification benchmarks."),
                        ("Integrating Multi-Disciplinary Tools & Workflows", "Real breakthroughs bridge technical engineering, human psychology, and economic viability.", "Combine operational workflows, cost sustainability, and user-centered design into one coherent system."),
                        ("Milestone Governance & Self-Accountability", "Large independent projects succeed through disciplined weekly shipping.", "Break your capstone into four verifiable weekly milestones with public progress artifacts."),
                    ]),
                    ("Module 4.2: Rigorous Stress-Testing & Refinement", [
                        ("Adversarial Testing & Edge-Case Hardening", "Subject your system to worst-case inputs and real user behavior before declaring completion.", "Document ten edge cases, induce controlled failures, and verify recovery behavior."),
                        ("Usability Validation with Real End Users", "If real people struggle to use your solution, the design is incomplete.", "Observe five real users interacting with your system without intervention and eliminate every friction point."),
                        ("Preparing Open Documentation & Replication Kits", "Enable peers and communities to adopt, adapt, and extend your work.", "Compile complete technical documentation, quick-start guides, and licensing notes."),
                    ]),
                    ("Module 4.3: Public Defense & Lifelong Capability", [
                        ("Structuring an Evidence-Backed Capstone Defense", "Present methodology, empirical outcomes, limitations, and future roadmap with clarity and rigor.", "Deliver a structured 15-minute presentation backed by live demonstration and verified data."),
                        ("Mentoring Emerging Self-Directed Learners", "Consolidate your mastery by guiding incoming learners through first-principles inquiry.", "Review and provide structured double-loop feedback on two Tier 1 learner projects."),
                        ("Card 4 Capstone: Final Master Capability Portfolio & Defense", "Complete and defend your original real-world capstone system for lifetime certification.", "Submit full source artifacts, field verification logs, and peer-defense responses."),
                    ]),
                ],
            },
        ],
    },
    "cybergogy": {
        "models": (CybergogicCourse, CybergogicModule, CybergogicLesson),
        "pillar": "IT & AI",
        "extra_field": "code_or_prompt_sandbox",
        "cards": [
            {
                "slug": "cybergogy-card-1-digital-core",
                "title": "Card 1: Web Architecture, Cloud Systems, Git & AI Verification",
                "tier": "tier_1",
                "is_free": True,
                "credential": "Cybergogy Tier 1 Foundation Record",
                "desc": "Master the foundational mechanics of modern digital systems: HTTP/DNS/cloud architecture, reproducible Git workflows, and disciplined AI verification.",
                "modules": [
                    ("Module 1.1: How the Modern Web & Cloud Actually Work", [
                        ("DNS, TLS/HTTPS, Reverse Proxies & Request Lifecycle", "Understand every hop from a user's browser to your application server and database so you can diagnose outages fast.", "Trace an HTTP request through DNS resolution, TLS handshake, Gunicorn/WSGI worker, Django routing, and SQL query execution."),
                        ("Environments, Environment Variables & Secret Hygiene", "Hardcoding API keys in source code exposes live financial and user data to instant compromise.", "Separate local `.env` configuration from cloud environment variables and verify secrets never enter Git history."),
                        ("Databases, Migrations & Relational Integrity", "Clean schema design and disciplined migrations prevent data corruption as applications evolve.", "Model foreign keys, unique constraints, and indexes explicitly, and always test migrations locally before production."),
                    ]),
                    ("Module 1.2: Reproducible Environments & Git Discipline", [
                        ("Virtual Environments, Dependency Pinning & Deterministic Builds", "Eliminate 'works on my machine' failures across Windows development and Linux cloud servers.", "Isolate dependencies in `venv`, pin exact versions in `requirements.txt`, and verify startup parity."),
                        ("Atomic Git Commits, Branch Safety & Rollback Recovery", "Clean version history lets you ship rapidly and revert any regression in seconds.", "Stage cohesive changes, write descriptive commit messages, and verify `git status` and diffs before every push."),
                        ("Automated Pre-Deploy Checks (`manage.py check` & Smoke Tests)", "Catching syntax, URL, or model errors before pushing saves minutes of failed cloud builds.", "Run system checks, migration checks, and template render checks automatically prior to every commit."),
                    ]),
                    ("Module 1.3: Structured Prompt Engineering & AI Verification", [
                        ("Specifying Architecture, Constraints & Edge Cases Clearly", "Vague prompts produce brittle code; precise specifications produce clean, modular systems.", "Provide exact file paths, model schemas, failure modes, and verification criteria in every engineering prompt."),
                        ("Independent Verification of AI-Generated Code & Outputs", "Never deploy unverified output blindly; treat every generated block as a pull request requiring audit.", "Inspect imports, auth decorators, SQL queries, and error handling before running in production."),
                        ("Card 1 Capstone: Deploying a Verified Cloud Micro-Service", "Configure, verify, and deploy a clean web endpoint with environment secrets and automated checks.", "Demonstrate live HTTPS response, clean Git history, and zero system-check warnings."),
                    ]),
                ],
            },
            {
                "slug": "cybergogy-card-2-fullstack",
                "title": "Card 2: Full-Stack Data Modeling, APIs & Multilingual Localization",
                "tier": "tier_2",
                "is_free": False,
                "credential": "Cybergogy Tier 2 Full-Stack Developer Certificate",
                "desc": "Engineer scalable, data-driven web platforms: generic multi-tenant architectures, REST API integrations, and seamless 7-language internationalization.",
                "modules": [
                    ("Module 2.1: Generic, Data-Driven Application Architecture", [
                        ("Replacing Hardcoded Pages with Registry-Driven Engines", "Duplicating views and templates for every new topic creates unmaintainable technical debt.", "Build centralized metadata registries and generic views that power unlimited courses or archives from one codebase."),
                        ("Query Optimization (`select_related` & `prefetch_related`)", "N+1 database queries silently cripple page load times as user traffic grows.", "Eliminate redundant SQL queries on list and detail pages using explicit relation prefetching."),
                        ("Clean URL Namespaces, Reverse Resolution & Breadcrumbs", "Hardcoded URLs break whenever routes evolve or language prefixes are added.", "Use named URL patterns with `reverse()` and `{% url %}` tags across every view and template."),
                    ]),
                    ("Module 2.2: External APIs, Payment Gateways & Webhooks", [
                        ("Server-to-Server REST Calls, Timeouts & Resilient Error Handling", "External APIs occasionally time out or return unexpected payloads; resilient code degrades gracefully.", "Set explicit timeouts, validate JSON schemas, and present clear user-safe fallback messages."),
                        ("Idempotent Payment Initialization & Callback Verification", "Double-charging or failing to unlock paid access destroys user trust immediately.", "Generate unique transaction references, verify server-side with the gateway API, and make activation idempotent."),
                        ("Asynchronous Webhooks & Cryptographic Signature Verification", "Users frequently close their browser before redirect callbacks finish; webhooks guarantee fulfillment.", "Verify HMAC-SHA512 webhook signatures and activate enrollments reliably in the background."),
                    ]),
                    ("Module 2.3: Multilingual i18n & RTL Localization", [
                        ("Configuring Django i18n URLs, `.po/.mo` Catalogs & Model Translations", "Serving learners across English, French, Spanish, Portuguese, Swahili, Arabic, and Igbo expands global reach.", "Combine `i18n_patterns`, compiled translation catalogs, and per-language database fields."),
                        ("Supporting Right-to-Left (RTL) Layouts & Multilingual Audio/PDFs", "Arabic learners deserve native RTL alignment and localized downloadable assets.", "Set `dir='rtl'` dynamically for Arabic and pass active language codes to audio and PDF generators."),
                        ("Card 2 Capstone: Multi-Language API-Integrated Web Module", "Build and verify a localized, database-backed feature with external API integration.", "Demonstrate clean SQL query counts, verified webhook handling, and 7-language switching."),
                    ]),
                ],
            },
            {
                "slug": "cybergogy-card-3-production",
                "title": "Card 3: Production Security, Hardening & Operational Automation",
                "tier": "tier_3",
                "is_free": False,
                "credential": "Cybergogy Tier 3 Systems & Security Certificate",
                "desc": "Harden live applications against real-world threats: authentication access controls, CSRF/XSS defense, automated diagnostics, and zero-downtime operations.",
                "modules": [
                    ("Module 3.1: Authentication, Authorization & Access Control", [
                        ("Enforcing Server-Side Permission & Enrollment Checks", "Hiding a button in HTML does not protect a route; every sensitive view must verify authorization server-side.", "Check authentication, ownership, and active enrollment status before serving protected lessons or downloads."),
                        ("CSRF Protection, Secure Cookies & Session Hardening", "Cross-site request forgery and session hijacking target state-changing endpoints.", "Enforce CSRF tokens on all POST forms, `HttpOnly`/`Secure` cookies, and strict `ALLOWED_HOSTS`."),
                        ("Input Validation, File Download Safety & Injection Prevention", "Untrusted user input must never flow unchecked into queries, file paths, or HTML templates.", "Use parameterized ORM queries, sanitize filenames, and rely on auto-escaped template variables."),
                    ]),
                    ("Module 3.2: Operational Automation & Management Commands", [
                        ("Writing Idempotent Django Management Commands", "Manual database edits in production are error-prone and unrepeatable.", "Encapsulate seeding, translation sync, and data repairs into idempotent `BaseCommand` scripts."),
                        ("Diagnosing Live Production Errors from Logs & Shell", "When a production incident occurs, systematic triage restores service in minutes.", "Inspect HTTP status codes, tracebacks, environment variables, and database state methodically."),
                        ("Caching Strategies for High-Latency Assets (Audio & PDFs)", "Regenerating MP3 audio or PDFs on every request wastes CPU and slows response times.", "Set appropriate `Cache-Control` headers and reuse deterministic outputs where safe."),
                    ]),
                    ("Module 3.3: Continuous Integration & Release Safety", [
                        ("Zero-Downtime Migration Patterns", "Destructive schema changes can lock tables or break running workers during deploys.", "Add nullable fields first, backfill data safely, and switch application reads cleanly."),
                        ("Automated Health Checks & End-to-End Smoke Verification", "Verify critical user journeys immediately after every deployment.", "Test homepage, login, language switching, audio streaming, checkout initialization, and certificate verification."),
                        ("Card 3 Capstone: Production Hardening & Automation Audit", "Audit an application for security, performance, and deploy automation gaps and ship fixes.", "Deliver a hardened codebase with automated management commands and verified security controls."),
                    ]),
                ],
            },
            {
                "slug": "cybergogy-card-4-scale",
                "title": "Card 4: High-Availability Systems, Observability & Live Architecture",
                "tier": "tier_3",
                "is_free": False,
                "credential": "Cybergogy Master Systems Architect Credential",
                "desc": "Design resilient, globally scalable digital platforms: observability, disaster recovery, performance engineering, and end-to-end technical leadership.",
                "modules": [
                    ("Module 4.1: Observability & Performance Engineering", [
                        ("Structured Logging, Latency Budgets & Bottleneck Profiling", "You cannot optimize what you do not measure; instrument critical paths first.", "Measure endpoint latency, database query time, and external API response durations."),
                        ("Static Asset Compression, CDN Delivery & Mobile Bandwidth Efficiency", "Learners on mobile networks need fast, lightweight pages that load reliably.", "Serve compressed static assets via WhiteNoise/CDN and lazy-load heavy media streams."),
                        ("Graceful Fallbacks for Third-Party Service Outages", "When an external TTS or payment provider experiences downtime, your app must remain usable.", "Implement clean fallback handlers and informative status responses instead of unhandled 500 errors."),
                    ]),
                    ("Module 4.2: Disaster Recovery & Data Stewardship", [
                        ("Automated Database Backups & Verified Restore Drills", "An untested backup is not a backup; verify restoration regularly.", "Schedule automated PostgreSQL snapshots and test full restoration into an isolated staging database."),
                        ("Audit Trails for Financial & Credential Records", "Immutable timestamps and unique verification codes protect institutional credibility.", "Log transaction references, activation timestamps, and cryptographic certificate codes permanently."),
                        ("Capacity Planning & Horizontal Scaling Readiness", "Ensure stateless application workers so traffic spikes can be absorbed smoothly.", "Keep session and media state externalized from ephemeral container filesystems."),
                    ]),
                    ("Module 4.3: Technical Architecture Leadership", [
                        ("Writing Clear Architecture Decision Records (ADRs)", "Documenting why key technical trade-offs were chosen aligns teams over years.", "Record context, options considered, chosen architecture, and consequences for every major subsystem."),
                        ("Leading Live Production Launches & Post-Incident Reviews", "Blameless post-mortems turn operational surprises into permanent system resilience.", "Conduct structured timeline reviews focused on systemic safeguards rather than individual blame."),
                        ("Card 4 Capstone: Enterprise Platform Architecture & Live Defense", "Design, implement, and verify a production-grade multi-service platform end to end.", "Demonstrate live deployment, automated tests, backup recovery, and architectural documentation."),
                    ]),
                ],
            },
        ],
    },
}


class Command(BaseCommand):
    help = "Seeds 4 Cards x 3 Modules x 3 Lessons (36 deep lessons per framework, 144 total) across Pedagogy, Andragogy, Heutagogy, and Cybergogy."

    def handle(self, *args, **options):
        for fw_key, spec in CURRICULUM.items():
            Course, Module, Lesson = spec["models"]
            pillar = spec["pillar"]
            extra_field = spec["extra_field"]

            # Remove short placeholder cards if present so clean 4-Card standard replaces them
            Course.objects.filter(slug__in=[
                f"{fw_key}-card-2-engagement",
                f"{fw_key}-card-3-assessment",
                f"{fw_key}-card-2-venture-ops",
                f"{fw_key}-card-3-leadership",
                f"{fw_key}-card-2-synthesis",
                f"{fw_key}-card-3-capstone",
                f"{fw_key}-card-2-fullstack",
                f"{fw_key}-card-3-production",
            ]).delete()

            for c_idx, c_data in enumerate(spec["cards"], start=1):
                course, _ = Course.objects.update_or_create(
                    slug=c_data["slug"],
                    defaults={
                        "title": c_data["title"],
                        "pillar": pillar,
                        "description": c_data["desc"],
                        "tier": c_data["tier"],
                        "is_free_tier": c_data["is_free"],
                        "credential_awarded": c_data["credential"],
                        "duration_hours": 12,
                        "is_featured": (c_idx == 1),
                    },
                )
                # Ensure clean 3 modules x 3 lessons per card
                course.modules.all().delete()

                for m_idx, (m_title, lessons) in enumerate(c_data["modules"], start=1):
                    mod = Module.objects.create(
                        course=course,
                        title=m_title,
                        order=m_idx,
                        tier=c_data["tier"],
                    )
                    for l_idx, (l_title, why_txt, core_rule) in enumerate(lessons, start=1):
                        # Card 1 is 100% free; Cards 2-4 have Lesson 1 of every module free as a rich preview
                        is_preview = c_data["is_free"] or (l_idx == 1)
                        lesson_kwargs = {
                            "module": mod,
                            "title": f"Lesson {m_idx}.{l_idx}: {l_title}",
                            "order": l_idx,
                            "estimated_minutes": 30,
                            "is_free_preview": is_preview,
                            "learning_objectives": (
                                f"1. Explain the core mechanism behind {l_title} in plain, operational terms.\n"
                                f"2. Execute the 4-step field protocol for {l_title} under real-time constraints.\n"
                                f"3. Diagnose and prevent the top three failure traps associated with {l_title}."
                            ),
                            "why_it_matters": (
                                f"{why_txt} In high-stakes real-time environments, professionals who master {l_title} "
                                f"respond with calm precision instead of guesswork, protecting both client trust and career credibility."
                            ),
                            "core_explanation": (
                                f"Core Operational Principle:\n{core_rule}\n\n"
                                f"Memory Anchor & Decision Framework:\n"
                                f"Whenever you encounter {l_title} in the field, evaluate three elements in order: "
                                f"(1) Context & Boundary Conditions—what constraints are active right now; "
                                f"(2) Primary Mechanism—which lever directly controls the outcome; and "
                                f"(3) Verification Signal—what measurable evidence proves the action succeeded."
                            ),
                            "step_by_step_guide": (
                                f"Step 1 — Baseline Assessment (Minutes 1–5): Inspect the current state, gather objective inputs, and define the exact target outcome before touching any lever.\n"
                                f"Step 2 — Structured Execution (Minutes 6–15): Apply {core_rule} systematically without skipping intermediate checks.\n"
                                f"Step 3 — Stress & Edge-Case Verification (Minutes 16–22): Test your output against realistic constraints and confirm zero regressions.\n"
                                f"Step 4 — Documentation & Handover (Minutes 23–30): Record key parameters, evidence of completion, and next-step safeguards."
                            ),
                            "safety_and_traps": (
                                f"Trap 1 — Rushing Past Diagnosis: Acting before verifying baseline conditions wastes effort and compounds errors.\n"
                                f"Trap 2 — Unverified Assumptions: Never assume an intermediate step succeeded without checking an objective signal.\n"
                                f"Trap 3 — Skipping Recovery Plans: Always define your rollback or fallback action before executing irreversible changes."
                            ),
                            "real_life_scenario": (
                                f"Real-Time Field Scenario:\n"
                                f"A practitioner is called into an urgent live situation requiring {l_title} with tight deadlines and incomplete initial information. "
                                f"Instead of panicking or guessing, they apply the 4-step protocol: they isolate the baseline facts in 5 minutes, execute the core decision rule cleanly, "
                                f"catch a subtle edge-case trap during Step 3 verification, and deliver a documented, reliable outcome that earns immediate stakeholder confidence."
                            ),
                            "practice_activity": (
                                f"Hands-On Retention Drill (20 Minutes):\n"
                                f"1. Without looking at your notes, write down the 3 core steps and 3 traps of {l_title} from memory.\n"
                                f"2. Apply the protocol to a concrete real-world case from your own work or study domain.\n"
                                f"3. Explain your solution aloud in 90 seconds as if briefing a client or evaluator."
                            ),
                            "checkpoint_questions": (
                                f"1. Why does skipping baseline verification before executing {l_title} cause downstream failure?\n"
                                f"2. State the exact 'If-Then-Because' decision rule for {l_title} in your own words.\n"
                                f"3. What objective verification signal confirms your execution succeeded under real-time pressure?"
                            ),
                        }
                        lesson_kwargs[extra_field] = (
                            f"Applied Field Extension ({fw_key.title()}): Design and execute a live mini-artifact demonstrating {l_title}, "
                            f"documenting both your execution steps and your verification evidence."
                        )
                        Lesson.objects.create(**lesson_kwargs)

            self.stdout.write(
                self.style.SUCCESS(
                    f"{fw_key.upper()}: {Course.objects.count()} Cards | {Module.objects.count()} Modules | {Lesson.objects.count()} Deep Lessons"
                )
            )
