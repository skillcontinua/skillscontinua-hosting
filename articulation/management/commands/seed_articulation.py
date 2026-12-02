# C:\hosting\skillscontinua_hosting\articulation\management\commands\seed_articulation.py
from django.core.management.base import BaseCommand
from articulation.models import (
    ArticulationCourse,
    ArticulationModule,
    ArticulationLesson,
)


class Command(BaseCommand):
    help = "Seeds comprehensive Universal Articulation & Communication courses across Tiers 1, 2, and 3."

    def handle(self, *args, **options):
        curriculum = [
            # =================================================================
            # TIER 1: UNIVERSAL FOUNDATION (FREE ACCESS FOR ALL LEARNERS)
            # =================================================================
            {
                "slug": "articulation-foundation-clarity",
                "defaults": {
                    "title": "Articulation & Clear Speech — Tier 1: Universal Foundation",
                    "pillar": "Universal Communication & Career Readiness",
                    "track": "Foundation",
                    "tier": "tier_1",
                    "is_free_tier": True,
                    "level": "Foundation",
                    "language": "en",
                    "duration_hours": 6,
                    "credential_awarded": "Tier 1 Articulation & Clarity Readiness Record",
                    "description": (
                        "FREE UNIVERSAL COURSE: Open to every learner on SkillsContinua. "
                        "Build crisp diction, controlled pacing, calm breath support, active listening, "
                        "and clear everyday explanations for interviews, clients, classrooms, and teams."
                    ),
                    "communication_focus": (
                        "1. Crisp consonant articulation and audible diaphragmatic projection.\n"
                        "2. Controlled speaking pace (130-150 WPM) with intentional pauses.\n"
                        "3. Structuring explanations clearly using Bottom Line Up Front (BLUF).\n"
                        "4. Active listening, summarizing, and Teach-Back confirmation."
                    ),
                    "required_tools": (
                        "Quiet Practice Space, Smartphone Voice Recorder, Mirror, Notebook & Pen, Glass of Water"
                    ),
                    "safety_guidelines": (
                        "1. Protect personal and client privacy—omit real phone numbers, addresses, or confidential records in practice recordings.\n"
                        "2. Stay hydrated and avoid straining your throat; project from diaphragmatic breath rather than shouting."
                    ),
                    "field_tips_summary": (
                        "Slow down by 15% when stating numbers, prices, names, or safety steps, "
                        "and replace filler words ('um', 'like', 'you know') with a calm 1-second pause."
                    ),
                    "course_glossary_overview": (
                        "Diction, Diaphragmatic Breathing, Pacing (WPM), Inflection, BLUF (Bottom Line Up Front), "
                        "Active Listening, Paraphrasing, and Teach-Back Confirmation."
                    ),
                    "is_featured": True,
                },
                "modules": [
                    {
                        "order": 1,
                        "title": "Module 1: Vocal Mechanics, Diction & Intentional Pacing",
                        "tier": "tier_1",
                        "summary": "Breath support, consonant clarity, pacing control, and eliminating filler words.",
                        "lessons": [
                            {
                                "order": 1,
                                "title": "Lesson 1: Breath Support, Crisp Diction & Pacing Control",
                                "estimated_minutes": 35,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Maintain upright posture and steady diaphragmatic breath support while speaking.\n"
                                    "- Pronounce final consonants clearly so numbers, terms, and instructions are unmistakable.\n"
                                    "- Use 1-second pauses instead of filler words when transitioning between points."
                                ),
                                "why_it_matters": (
                                    "Whether you are explaining a repair quote, answering an interview question, or teaching a class, "
                                    "clear diction and steady pacing build immediate trust and prevent costly misunderstandings."
                                ),
                                "core_explanation": (
                                    "Articulation is physical clarity—how cleanly your breath, tongue, lips, and jaw shape each word.\n\n"
                                    "THREE CORE DELIVERY HABITS:\n"
                                    "1. Breath Support: Inhale steadily before speaking so your voice stays strong through the last word.\n"
                                    "2. Consonant Release: Finish word endings (-t, -d, -k, -p, -s), especially on numbers ('15' vs '50') and technical terms.\n"
                                    "3. Strategic Pauses: Pause 1 full second after key facts instead of filling silence with 'um' or 'you know'."
                                ),
                                "visual_diagram_code": (
                                    "Upright Posture & Steady Inhale\n"
                                    "   --> Crisp Consonant Release (-t, -d, -k, -p, -s)\n"
                                    "   --> Measured Pace (130-150 WPM)\n"
                                    "   --> 1-Second Pause & Listener Check"
                                ),
                                "step_by_step_guide": (
                                    "1. Stand or sit upright with relaxed shoulders and take a slow 4-second inhale.\n"
                                    "2. Record yourself reading a 3-sentence introduction and a price/measurement quote at normal speed.\n"
                                    "3. Listen back and circle every rushed number, dropped word ending, or filler word.\n"
                                    "4. Re-record at 85% speed, pausing 1 full second after every sentence.\n"
                                    "5. Compare both recordings to verify every word and digit is effortless to understand."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Trailing Off at Sentence End): Dropping volume on the final word hides key numbers and conditions.\n"
                                    "- TRAP (Rushing Under Nervousness): Fast speech makes listeners work harder and reduces perceived confidence.\n"
                                    "- TRAP (Throat Strain): Push air smoothly from your diaphragm instead of forcing volume from your throat."
                                ),
                                "real_life_scenario": (
                                    "During a phone consultation or job interview, a candidate speaks rapidly and blurs figures. "
                                    "By slowing down 15%, finishing consonants, and pausing after each point, the listener follows "
                                    "every detail on the first hearing."
                                ),
                                "practice_activity": (
                                    "Record a 45-second voice note stating your name, what you do, and three clear steps "
                                    "for completing a task in your field. Re-record until zero digits or endings are blurred."
                                ),
                                "speaking_exercise": (
                                    "Read aloud twice—first slowly with crisp endings, second at conversational pace:\n"
                                    "'Good morning. Today's inspection takes thirty minutes, costs fifteen thousand, and includes a written safety check.'"
                                ),
                                "reflection_prompt": (
                                    "Which specific sounds, word endings, or filler words did you notice most when playing back your first recording?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why should you slow down when stating numbers, prices, or safety rules?\n"
                                    "2. What should replace filler words like 'um' or 'you know' when pausing to think?\n"
                                    "3. How does posture affect vocal projection?"
                                ),
                            },
                            {
                                "order": 2,
                                "title": "Lesson 2: Vocal Stress, Tone Warmth & Confident Openings",
                                "estimated_minutes": 35,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Use downward inflection on statements to sound decisive rather than uncertain.\n"
                                    "- Stress the single most important keyword in each sentence.\n"
                                    "- Deliver a calm, confident 15-second greeting and self-introduction."
                                ),
                                "why_it_matters": (
                                    "Ending every statement with a rising pitch ('uptalk') makes facts sound like guesses. "
                                    "Controlled inflection and keyword stress signal competence, warmth, and reliability."
                                ),
                                "core_explanation": (
                                    "How you emphasize words guides the listener's attention:\n\n"
                                    "1. Downward Inflection for Facts: Let your pitch settle slightly downward at the end of declarative sentences.\n"
                                    "2. Keyword Emphasis: Highlight the action, deadline, or figure ('The battery must be disconnected BEFORE opening the cover').\n"
                                    "3. Warmth + Clarity: Relax your jaw and smile slightly during greetings so your tone sounds welcoming rather than abrupt."
                                ),
                                "visual_diagram_code": (
                                    "Warm Greeting (Level Tone)\n"
                                    "   --> Stress Key Action / Number\n"
                                    "   --> Downward Pitch Finish (Decisive Close)"
                                ),
                                "step_by_step_guide": (
                                    "1. Write a 3-sentence introduction: who you are, what problem you solve, and how you help.\n"
                                    "2. Underline one keyword in each sentence.\n"
                                    "3. Practice saying each sentence aloud with a slight downward pitch on the final word.\n"
                                    "4. Record yourself and verify you do not sound like you are asking a question when stating a fact."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Uptalk on Statements): Rising pitch at the end of a quote or answer undermines authority.\n"
                                    "- TRAP (Monotone Delivery): Flat rhythm causes listeners to tune out within 20 seconds."
                                ),
                                "real_life_scenario": (
                                    "Two applicants give the exact same qualification summary. The one who uses steady volume, "
                                    "stresses key outcomes, and closes sentences with calm downward inflection sounds far more prepared."
                                ),
                                "practice_activity": (
                                    "Record a 20-second introduction for a client or employer, emphasizing three underlined keywords "
                                    "and landing firmly on the final word of each sentence."
                                ),
                                "speaking_exercise": (
                                    "Say this sentence three times, shifting emphasis to the capitalized word each time:\n"
                                    "1) 'WE can finish the installation before noon.'\n"
                                    "2) 'We CAN finish the installation before noon.'\n"
                                    "3) 'We can finish the installation BEFORE NOON.'"
                                ),
                                "reflection_prompt": (
                                    "When you feel nervous, does your pitch rise at the end of sentences or drop too low to hear?"
                                ),
                                "checkpoint_questions": (
                                    "1. What impression does rising pitch ('uptalk') create on declarative statements?\n"
                                    "2. How does stressing one keyword per sentence help a listener?"
                                ),
                            },
                        ],
                    },
                    {
                        "order": 2,
                        "title": "Module 2: Structured Explanations (BLUF) & Active Listening",
                        "tier": "tier_1",
                        "summary": "Leading with the main point, translating jargon, and confirming mutual understanding.",
                        "lessons": [
                            {
                                "order": 1,
                                "title": "Lesson 3: Bottom Line Up Front (BLUF) & Plain-Language Clarity",
                                "estimated_minutes": 40,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Lead every explanation with the Bottom Line Up Front (BLUF) in one clear sentence.\n"
                                    "- Translate specialist jargon into plain, everyday outcomes.\n"
                                    "- Confirm mutual agreement using a concise Teach-Back question."
                                ),
                                "why_it_matters": (
                                    "People remember the first sentence best. Leading with your conclusion before supporting details "
                                    "saves time, prevents confusion, and helps clients, supervisors, and peers make fast decisions."
                                ),
                                "core_explanation": (
                                    "Use the 3-step BLUF pattern whenever giving an update, diagnosis, or recommendation:\n\n"
                                    "1. Bottom Line (1 Sentence): State the main conclusion or action immediately.\n"
                                    "2. Plain Reason (1-2 Sentences): Explain why it matters in everyday language.\n"
                                    "3. Next Step & Confirmation: State exact cost/time/action and ask a confirming question."
                                ),
                                "visual_diagram_code": (
                                    "1. Bottom Line First (1 Sentence)\n"
                                    "   --> 2. Plain-Language Reason\n"
                                    "   --> 3. Action, Cost & Timeline\n"
                                    "   --> 4. Confirm Understanding"
                                ),
                                "step_by_step_guide": (
                                    "1. Write down the single main takeaway the listener needs first.\n"
                                    "2. Deliver that takeaway in sentence one without backstory or apologies.\n"
                                    "3. Explain the cause or benefit in plain words, pairing any technical term with a simple comparison.\n"
                                    "4. State the exact next step, timeline, and cost (if applicable).\n"
                                    "5. Ask a confirming question such as: 'Does that plan and timeline work for you?'"
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Burying the Lead): Giving a long technical history before saying whether the problem is solved.\n"
                                    "- TRAP (Unexplained Acronyms): Using specialist codes without translating them into practical impact.\n"
                                    "- TRAP (Assuming Silence Means Agreement): Always ask for explicit confirmation before proceeding."
                                ),
                                "real_life_scenario": (
                                    "Instead of reciting technical fault codes to a waiting customer, a technician says: "
                                    "'We can restore full power today in one hour by replacing the worn connector for ₦12,000. Shall I go ahead?' "
                                    "The customer understands immediately and approves."
                                ),
                                "practice_activity": (
                                    "Take three technical terms from your study track or trade and rewrite each into a 2-sentence "
                                    "BLUF explanation that anyone outside your field can understand immediately."
                                ),
                                "speaking_exercise": (
                                    "Deliver a 30-second BLUF update aloud explaining a delay or repair recommendation "
                                    "without using a single filler word or unexplained acronym."
                                ),
                                "reflection_prompt": (
                                    "In your daily conversations, do you tend to start with background details or with the main point? How can BLUF improve your next update?"
                                ),
                                "checkpoint_questions": (
                                    "1. What belongs in the very first sentence of a BLUF explanation?\n"
                                    "2. How should you handle technical terms when speaking to a non-specialist?\n"
                                    "3. Why close an explanation with a confirming question?"
                                ),
                            },
                            {
                                "order": 2,
                                "title": "Lesson 4: Active Listening, Paraphrasing & Accurate Questioning",
                                "estimated_minutes": 40,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Listen without interrupting until the speaker finishes their core thought.\n"
                                    "- Paraphrase requirements back in one concise summary sentence.\n"
                                    "- Use open vs. closed questions intentionally to diagnose problems fast."
                                ),
                                "why_it_matters": (
                                    "Half of clear articulation is accurate listening. Repeating back what you heard prevents rework, "
                                    "disputes, and misdiagnosed tasks."
                                ),
                                "core_explanation": (
                                    "THE L-P-C LISTENING LOOP:\n"
                                    "1. Listen Fully: Hold your reply for 1 beat after the other person stops speaking.\n"
                                    "2. Paraphrase & Verify: 'So just to confirm, you need X completed by Y—is that right?'\n"
                                    "3. Clarify with Targeted Questions: Start broad ('What happened right before it stopped?'), then narrow ('Did the indicator light flash red or stay off?')."
                                ),
                                "visual_diagram_code": (
                                    "Listen Without Interrupting\n"
                                    "   --> 1-Beat Pause\n"
                                    "   --> Paraphrase Summary ('So to confirm...')\n"
                                    "   --> Targeted Open/Closed Question"
                                ),
                                "step_by_step_guide": (
                                    "1. During your next conversation or client intake, take brief bullet notes of key facts.\n"
                                    "2. Wait 1 full second after the speaker finishes before replying.\n"
                                    "3. Summarize their request in 1-2 plain sentences.\n"
                                    "4. Ask one open question ('How...' or 'What...') followed by one closed confirmation question."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Interrupting Early): Jumping to a solution before hearing all constraints leads to wrong quotes.\n"
                                    "- TRAP (Stacked Questions): Asking three questions at once confuses the listener—ask one at a time."
                                ),
                                "real_life_scenario": (
                                    "A client asks for 'a quick website or flyer.' By paraphrasing their goal and asking two targeted questions "
                                    "about audience and deadline, you uncover what they actually need before quoting."
                                ),
                                "practice_activity": (
                                    "Have a 3-minute conversation with a peer or family member about a task they need done. "
                                    "Practice pausing 1 second before replying and summarizing their points before offering advice."
                                ),
                                "speaking_exercise": (
                                    "Practice this confirmation line aloud with calm, steady pacing:\n"
                                    "'To make sure I have everything right: you want the inspection done tomorrow morning and a written summary before 2 PM. Did I miss anything?'"
                                ),
                                "reflection_prompt": (
                                    "Do you usually plan your reply while the other person is still talking, or listen until they finish?"
                                ),
                                "checkpoint_questions": (
                                    "1. What are the three steps of the L-P-C listening loop?\n"
                                    "2. When should you use an open question versus a closed question?"
                                ),
                            },
                        ],
                    },
                ],
            },
            # =================================================================
            # TIER 2: PROFESSIONAL WORKPLACE, INTERVIEWS & CLIENT COMMUNICATION
            # =================================================================
            {
                "slug": "articulation-professional-workplace",
                "defaults": {
                    "title": "Articulation & Workplace Influence — Tier 2: Interviews, Clients & Teams",
                    "pillar": "Professional Communication & Employability",
                    "track": "Professional",
                    "tier": "tier_2",
                    "is_free_tier": False,
                    "level": "Intermediate",
                    "language": "en",
                    "duration_hours": 8,
                    "credential_awarded": "Tier 2 Professional Articulation Proficiency Certificate",
                    "description": (
                        "Master structured job interview answers (STAR), confident price and scope conversations, "
                        "calm objection handling, and concise workplace handovers."
                    ),
                    "communication_focus": (
                        "1. Answering interview and competency questions concisely using STAR.\n"
                        "2. Presenting quotes, timelines, and boundaries without hesitation.\n"
                        "3. Handling complaints and objections calmly with Acknowledge-Clarify-Resolve."
                    ),
                    "required_tools": (
                        "Smartphone Video/Voice Recorder, Notebook, Sample Resume or Service Price Sheet"
                    ),
                    "safety_guidelines": (
                        "1. Never exaggerate credentials, safety compliance, or delivery timelines during interviews or client pitches.\n"
                        "2. Document agreed scope and pricing in writing after verbal confirmation."
                    ),
                    "field_tips_summary": (
                        "State your price or timeline calmly and stop talking—nervous over-explaining after stating a quote "
                        "invites unnecessary discounting."
                    ),
                    "course_glossary_overview": (
                        "STAR Method, Scope Boundary, Value Framing, Acknowledge-Clarify-Resolve (ACR), and Shift Handover Brief."
                    ),
                    "is_featured": True,
                },
                "modules": [
                    {
                        "order": 1,
                        "title": "Module 1: Structured Interview Answers (STAR) & Value Pitches",
                        "tier": "tier_2",
                        "summary": "Delivering 60-second evidence-backed answers in interviews and client introductions.",
                        "lessons": [
                            {
                                "order": 1,
                                "title": "Lesson 1: Mastering the 60-Second STAR Answer",
                                "estimated_minutes": 45,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Structure behavioral and technical interview answers using Situation, Task, Action, Result (STAR).\n"
                                    "- Keep each story under 75 seconds with measurable outcomes.\n"
                                    "- Eliminate vague group answers ('we did') by clearly stating your own actions ('I diagnosed...')."
                                ),
                                "why_it_matters": (
                                    "Interviewers rarely reject candidates for lack of skill alone—they reject rambling answers that fail to show "
                                    "what the candidate personally did and what result it produced."
                                ),
                                "core_explanation": (
                                    "THE 60-SECOND STAR TIMING BUDGET:\n"
                                    "- Situation (10 sec): Where and what was happening.\n"
                                    "- Task (10 sec): What problem or standard you had to meet.\n"
                                    "- Action (25 sec): Exact 2-3 steps YOU took.\n"
                                    "- Result (15 sec): Measurable outcome, time saved, or lesson applied."
                                ),
                                "visual_diagram_code": (
                                    "Situation (10s) --> Task (10s) --> Your Action (25s) --> Measurable Result (15s)"
                                ),
                                "step_by_step_guide": (
                                    "1. Pick one real problem you solved in school, a workshop, a job, or a community project.\n"
                                    "2. Write one bullet each for Situation, Task, Action, and Result.\n"
                                    "3. Time yourself speaking the answer aloud with a stopwatch.\n"
                                    "4. Trim backstory until the full answer lands between 50 and 75 seconds."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (45-Second Backstory): Spending almost the entire answer setting the scene.\n"
                                    "- TRAP (No Result): Stopping after the action without stating what improved."
                                ),
                                "real_life_scenario": (
                                    "Asked 'Tell me about a time you fixed a difficult issue under pressure,' a candidate delivers a crisp "
                                    "60-second STAR story ending with 'which cut downtime from 4 hours to 35 minutes.'"
                                ),
                                "practice_activity": (
                                    "Record two 60-second STAR answers: one about solving a technical/practical problem, "
                                    "and one about handling a tight deadline."
                                ),
                                "speaking_exercise": (
                                    "Practice transitioning cleanly into your Result sentence:\n"
                                    "'As a result, we completed the job ahead of schedule with zero safety issues and passed inspection on the first check.'"
                                ),
                                "reflection_prompt": (
                                    "Which part of STAR—Situation, Task, Action, or Result—do you usually skip or rush?"
                                ),
                                "checkpoint_questions": (
                                    "1. How much of a 60-second STAR answer should focus on your Action and Result?\n"
                                    "2. Why should you use 'I' rather than only 'we' when describing your action?"
                                ),
                            },
                            {
                                "order": 2,
                                "title": "Lesson 2: Explaining Quotes, Scope & Objections Calmly",
                                "estimated_minutes": 45,
                                "is_free_preview": False,
                                "learning_objectives": (
                                    "- Present service fees and timelines calmly without apologizing.\n"
                                    "- Frame cost around safety, durability, and problem resolution.\n"
                                    "- Respond to price or delay objections using Acknowledge-Clarify-Resolve."
                                ),
                                "why_it_matters": (
                                    "Skilled professionals often lose fair pay because they sound hesitant when stating prices or defensive when questioned."
                                ),
                                "core_explanation": (
                                    "ACKNOWLEDGE - CLARIFY - RESOLVE (ACR):\n"
                                    "1. Acknowledge Calmly: 'I understand you want to keep costs predictable.'\n"
                                    "2. Clarify Value & Scope: Explain what is included (genuine parts, testing, warranty).\n"
                                    "3. Resolve with Clear Options: Offer Option A (full standard) vs. Option B (phased approach) without cutting safety."
                                ),
                                "visual_diagram_code": (
                                    "State Quote & Pause\n"
                                    "   --> Acknowledge Concern\n"
                                    "   --> Clarify Scope & Safety\n"
                                    "   --> Offer Clear Options"
                                ),
                                "step_by_step_guide": (
                                    "1. Write out your standard service quote in 3 plain sentences: outcome, what is included, and total price.\n"
                                    "2. Practice stating the price clearly and pausing 2 full seconds afterward.\n"
                                    "3. Rehearse a calm ACR response to 'Can you reduce the price?'"
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Apologetic Pricing): Saying 'Sorry, it's a bit expensive...' invites immediate pushback.\n"
                                    "- TRAP (Compromising Safety for a Discount): Never remove essential protection or testing just to lower a quote."
                                ),
                                "real_life_scenario": (
                                    "When a client questions a solar or repair quote, the technician calmly breaks down parts, testing, "
                                    "and warranty coverage, keeping the client's trust and winning the contract."
                                ),
                                "practice_activity": (
                                    "Role-play or record a 45-second quote presentation and a 30-second ACR objection response."
                                ),
                                "speaking_exercise": (
                                    "Say aloud with steady pacing and a 2-second pause at the end:\n"
                                    "'The complete service, including genuine components, full safety testing, and a 90-day workmanship guarantee, is ₦35,000.'"
                                ),
                                "reflection_prompt": (
                                    "What happens to your speaking speed when someone challenges your price or opinion?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why should you pause silently right after stating a price?\n"
                                    "2. What do A, C, and R stand for in objection handling?"
                                ),
                            },
                        ],
                    },
                ],
            },
            # =================================================================
            # TIER 3: LEADERSHIP, PUBLIC SPEAKING & MENTORSHIP
            # =================================================================
            {
                "slug": "articulation-leadership-public-speaking",
                "defaults": {
                    "title": "Articulation & Executive Presence — Tier 3: Public Speaking & Leadership",
                    "pillar": "Leadership Communication & Mentorship",
                    "track": "Leadership",
                    "tier": "tier_3",
                    "is_free_tier": False,
                    "level": "Advanced",
                    "language": "en",
                    "duration_hours": 10,
                    "credential_awarded": "Tier 3 Master Articulation & Leadership QR Certificate",
                    "description": (
                        "Command rooms, lead teams, deliver memorable talks, handle high-stakes feedback, "
                        "and mentor others with clarity and composure."
                    ),
                    "communication_focus": (
                        "1. Structuring persuasive talks (Hook, 3 Pillars, Call to Action).\n"
                        "2. Delivering constructive feedback using Situation-Behavior-Impact (SBI).\n"
                        "3. Teaching complex skills clearly to apprentices and teams."
                    ),
                    "required_tools": (
                        "Camera/Phone Tripod for Posture & Gesture Review, Timer, Presentation Outline Cards"
                    ),
                    "safety_guidelines": (
                        "1. Maintain respectful, non-humiliating language during feedback and conflict resolution.\n"
                        "2. Verify audience comprehension before delegating hazardous or critical tasks."
                    ),
                    "field_tips_summary": (
                        "Anchor your feet, keep gestures open between waist and chest height, and make 3-second eye contact "
                        "with individual listeners across the room."
                    ),
                    "course_glossary_overview": (
                        "Executive Presence, Hook-Pillars-CTA, SBI Feedback Model, Vocal Variety, and Signposting."
                    ),
                    "is_featured": False,
                },
                "modules": [
                    {
                        "order": 1,
                        "title": "Module 1: Persuasive Presentations & Difficult Conversations",
                        "tier": "tier_3",
                        "summary": "Public speaking structure, physical presence, and calm SBI feedback.",
                        "lessons": [
                            {
                                "order": 1,
                                "title": "Lesson 1: Structuring a High-Impact 5-Minute Presentation",
                                "estimated_minutes": 50,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Open a presentation with a concrete problem, statistic, or question in the first 15 seconds.\n"
                                    "- Organize the body into three signposted points.\n"
                                    "- Close with one unmistakable Call to Action."
                                ),
                                "why_it_matters": (
                                    "Leaders win buy-in from investors, communities, and teams by making complex ideas easy to follow and act upon."
                                ),
                                "core_explanation": (
                                    "THE 5-MINUTE TALK BLUEPRINT:\n"
                                    "1. Hook (30 sec): Relevant problem or real outcome.\n"
                                    "2. Road Map (15 sec): 'Today we will cover three practical steps...'\n"
                                    "3. Three Signposted Pillars (3.5 min): Point -> Evidence/Example -> Takeaway.\n"
                                    "4. Memorable Close & CTA (45 sec): Restate core message and name the exact next action."
                                ),
                                "visual_diagram_code": (
                                    "Hook (30s) --> 3-Point Road Map (15s) --> Pillar 1 + 2 + 3 --> Specific Call to Action (45s)"
                                ),
                                "step_by_step_guide": (
                                    "1. Draft a 1-page outline using bullet keywords rather than a full word-for-word script.\n"
                                    "2. Record yourself standing on camera delivering the 5-minute talk.\n"
                                    "3. Watch with the sound muted first to check posture, fidgeting, and hand gestures.\n"
                                    "4. Listen with eyes closed second to check vocal energy, transitions, and pauses."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Reading Slides Word-for-Word): Breaks eye contact and signals low mastery.\n"
                                    "- TRAP (Fading Out at the End): Never end with 'So yeah, that's basically it.'"
                                ),
                                "real_life_scenario": (
                                    "Pitching a community training initiative or business proposal in 5 minutes with clear signposts "
                                    "and a decisive closing call to action."
                                ),
                                "practice_activity": (
                                    "Record a 3-to-5-minute talk on a topic from your field using only 5 bullet prompts on an index card."
                                ),
                                "speaking_exercise": (
                                    "Deliver a strong closing statement without trailing off:\n"
                                    "'Clear communication turns technical skill into trusted leadership. Choose one habit from today and apply it in your very next conversation.'"
                                ),
                                "reflection_prompt": (
                                    "When watching your muted video recording, what physical habit stood out most?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why review a practice talk once muted and once with eyes closed?\n"
                                    "2. What makes a closing line stronger than 'That's all I have'?"
                                ),
                            },
                            {
                                "order": 2,
                                "title": "Lesson 2: Constructive Feedback & Coaching Others (SBI Model)",
                                "estimated_minutes": 45,
                                "is_free_preview": False,
                                "learning_objectives": (
                                    "- Deliver corrective feedback objectively using Situation, Behavior, Impact (SBI).\n"
                                    "- Separate observable behavior from personal assumptions.\n"
                                    "- Coach apprentices or teammates using clear demonstration and Teach-Back."
                                ),
                                "why_it_matters": (
                                    "Leaders and mentors must correct mistakes early without triggering defensiveness or resentment."
                                ),
                                "core_explanation": (
                                    "SITUATION - BEHAVIOR - IMPACT (SBI):\n"
                                    "1. Situation: Anchor the exact time and place ('During this morning's handover...').\n"
                                    "2. Behavior: Describe only observable facts ('...the checklist was left unsigned...').\n"
                                    "3. Impact: Explain the practical consequence ('...which delayed the next technician by 20 minutes.').\n"
                                    "4. Forward Question: 'How can we make sure it gets signed before wrap-up next time?'"
                                ),
                                "visual_diagram_code": (
                                    "Situation (When/Where) --> Behavior (Observable Fact) --> Impact (Consequence) --> Shared Fix"
                                ),
                                "step_by_step_guide": (
                                    "1. Write down an actual workflow or communication issue you need to address.\n"
                                    "2. Strip out judgment words ('careless', 'lazy', 'always') and replace with observable facts.\n"
                                    "3. Practice delivering the 3-sentence SBI statement calmly in private."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Public Reprimands): Correcting someone in front of peers or clients damages trust.\n"
                                    "- TRAP (Vague Labels): Saying 'Be more careful' gives no actionable step to fix."
                                ),
                                "real_life_scenario": (
                                    "A workshop lead uses SBI to correct a missed safety step with an apprentice, resulting in immediate "
                                    "compliance and stronger morale."
                                ),
                                "practice_activity": (
                                    "Rewrite two judgmental statements into calm, objective SBI feedback scripts and practice speaking them aloud."
                                ),
                                "speaking_exercise": (
                                    "Speak this SBI example at a calm, measured pace:\n"
                                    "'In yesterday's client call, when the delivery timeline wasn't stated upfront, the customer called back twice to check. Next time, let's state the exact window in the first minute.'"
                                ),
                                "reflection_prompt": (
                                    "How can switching from labels to observable SBI facts change difficult conversations in your work?"
                                ),
                                "checkpoint_questions": (
                                    "1. What do S, B, and I stand for in constructive feedback?\n"
                                    "2. Why must Behavior describe observable facts rather than motives?"
                                ),
                            },
                        ],
                    },
                ],
            },
        ]

        total_courses = 0
        total_lessons = 0

        for course_spec in curriculum:
            course, _ = ArticulationCourse.objects.update_or_create(
                slug=course_spec["slug"],
                defaults=course_spec["defaults"],
            )
            total_courses += 1

            for mod_spec in course_spec["modules"]:
                module, _ = ArticulationModule.objects.update_or_create(
                    course=course,
                    order=mod_spec["order"],
                    defaults={
                        "title": mod_spec["title"],
                        "tier": mod_spec["tier"],
                        "summary": mod_spec["summary"],
                    },
                )

                for lesson_spec in mod_spec["lessons"]:
                    lesson_defaults = {
                        k: v for k, v in lesson_spec.items() if k != "order"
                    }
                    ArticulationLesson.objects.update_or_create(
                        module=module,
                        order=lesson_spec["order"],
                        defaults=lesson_defaults,
                    )
                    total_lessons += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {total_courses} Articulation courses and {total_lessons} comprehensive lessons across Tiers 1, 2, and 3."
            )
        )