# C:\hosting\skillscontinua_hosting\articulation\management\commands\seed_articulation.py
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction

from articulation.models import (
    ArticulationCourse,
    ArticulationModule,
    ArticulationLesson,
)


class Command(BaseCommand):
    help = "Seeds 12 comprehensive Articulation lessons (4 per tier across Tiers 1, 2, and 3)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--skip-translate",
            action="store_true",
            help="Seed English only; do not auto-run translate_articulation_content.",
        )

    def handle(self, *args, **options):
        curriculum = [
            # =================================================================
            # TIER 1: UNIVERSAL FOUNDATION (4 LESSONS — FREE ACCESS)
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
                        "and clear everyday explanations across 4 foundational lessons."
                    ),
                    "communication_focus": (
                        "1. Breath support, crisp consonant endings, and calm pacing.\n"
                        "2. Downward statement inflection, keyword stress, and warm openings.\n"
                        "3. Bottom Line Up Front (BLUF) and plain-language explanations.\n"
                        "4. Active listening, paraphrasing, and targeted questioning."
                    ),
                    "required_tools": (
                        "Quiet Practice Space, Smartphone Voice Recorder, Mirror, Notebook & Pen, Glass of Water"
                    ),
                    "safety_guidelines": (
                        "1. Protect personal and client privacy in practice recordings.\n"
                        "2. Hydrate and speak from breath support rather than straining your throat."
                    ),
                    "field_tips_summary": (
                        "Slow down when stating numbers, prices, or instructions, and replace filler words "
                        "with a calm 1-second pause."
                    ),
                    "course_glossary_overview": (
                        "Diction, Diaphragmatic Breathing, Pacing, Downward Inflection, BLUF, "
                        "Active Listening, Paraphrasing, and Teach-Back."
                    ),
                    "is_featured": True,
                },
                "modules": [
                    {
                        "order": 1,
                        "title": "Module 1: Vocal Mechanics, Diction & Vocal Presence",
                        "tier": "tier_1",
                        "summary": "Breath control, crisp consonant articulation, pacing, and expressive stress.",
                        "lessons": [
                            {
                                "order": 1,
                                "title": "Lesson 1: Breath Support, Crisp Diction & Pacing Control",
                                "estimated_minutes": 30,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Maintain steady breath support from start to finish of every sentence.\n"
                                    "- Articulate final consonants cleanly so numbers and words are unmistakable.\n"
                                    "- Replace filler words with a calm 1-second pause."
                                ),
                                "why_it_matters": (
                                    "Clear word endings and steady pacing prevent costly misunderstandings in quotes, "
                                    "interviews, and everyday instructions."
                                ),
                                "core_explanation": (
                                    "Articulation is physical clarity—shaping breath, tongue, lips, and jaw cleanly.\n"
                                    "1. Breathe calmly before speaking so your voice holds strength to the last word.\n"
                                    "2. Release word endings clearly on numbers and key nouns.\n"
                                    "3. Pause 1 full second instead of saying 'um', 'uh', or 'you know'."
                                ),
                                "visual_diagram_code": (
                                    "Steady Breath --> Crisp Word Endings --> Controlled Pace --> 1-Second Pause"
                                ),
                                "step_by_step_guide": (
                                    "1. Sit or stand tall with relaxed shoulders and take a calm breath.\n"
                                    "2. Record a 30-second statement containing numbers and time estimates.\n"
                                    "3. Listen back, spot rushed phrases or dropped endings, and re-record at 85% speed."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Trailing Off): Dropping volume at the end of a sentence.\n"
                                    "- TRAP (Rushing Under Pressure): Speaking too fast for the listener to catch numbers."
                                ),
                                "real_life_scenario": (
                                    "Giving a clear time and cost estimate over the phone so the listener hears every digit cleanly."
                                ),
                                "practice_activity": (
                                    "Record two versions of a 30-second service or study summary and compare clarity."
                                ),
                                "speaking_exercise": (
                                    "Read aloud clearly: 'Good morning. Today's check takes thirty minutes, costs fifteen thousand, and includes a written summary.'"
                                ),
                                "reflection_prompt": (
                                    "Which word endings or numbers tend to blur when you speak quickly?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why is a 1-second pause stronger than a filler word?\n"
                                    "2. What happens when you drop volume on the final word of a sentence?"
                                ),
                            },
                            {
                                "order": 2,
                                "title": "Lesson 2: Vocal Stress, Tone Warmth & Confident Openings",
                                "estimated_minutes": 30,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Land statements with calm downward inflection rather than rising pitch.\n"
                                    "- Emphasize the key action or outcome word in each sentence.\n"
                                    "- Deliver a warm, steady 15-second self-introduction."
                                ),
                                "why_it_matters": (
                                    "Ending statements with upward pitch makes facts sound uncertain; clear stress and warmth "
                                    "build immediate rapport and confidence."
                                ),
                                "core_explanation": (
                                    "1. Use downward pitch at the end of factual statements.\n"
                                    "2. Stress one key word per sentence to guide listener focus.\n"
                                    "3. Keep jaw tension low and tone welcoming when opening a conversation."
                                ),
                                "visual_diagram_code": (
                                    "Warm Opening --> Key Word Stress --> Steady Mid-Range --> Downward Statement Finish"
                                ),
                                "step_by_step_guide": (
                                    "1. Write a 3-sentence introduction stating who you are and how you help.\n"
                                    "2. Underline one key word in each sentence.\n"
                                    "3. Speak aloud with a slight downward settle at the end of each sentence."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Uptalk on Facts): Making statements sound like questions.\n"
                                    "- TRAP (Flat Monotone): Lacking contrast so key points blend together."
                                ),
                                "real_life_scenario": (
                                    "Greeting a client, interviewer, or team member at the start of a meeting."
                                ),
                                "practice_activity": (
                                    "Record a 20-second introduction three times, shifting stress across your key words."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'WE can finish the setup BEFORE NOON, and I will confirm once tested.'"
                                ),
                                "reflection_prompt": (
                                    "Does your voice rise at the end of sentences when you feel nervous?"
                                ),
                                "checkpoint_questions": (
                                    "1. How does downward inflection change how a statement lands?\n"
                                    "2. Why stress only one main word per sentence?"
                                ),
                            },
                        ],
                    },
                    {
                        "order": 2,
                        "title": "Module 2: Structured Clarity (BLUF) & Active Listening",
                        "tier": "tier_1",
                        "summary": "Leading with the main point, plain language, active listening, and confirmation.",
                        "lessons": [
                            {
                                "order": 3,
                                "title": "Lesson 3: Bottom Line Up Front (BLUF) & Plain-Language Clarity",
                                "estimated_minutes": 30,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- State the Bottom Line Up Front in the very first sentence.\n"
                                    "- Translate technical terms or jargon into plain everyday impact.\n"
                                    "- Close with a clear next step and confirmation check."
                                ),
                                "why_it_matters": (
                                    "Listeners grasp and remember the first point best—leading with your conclusion saves time "
                                    "and prevents confusion."
                                ),
                                "core_explanation": (
                                    "1. BLUF First: Give the core answer or recommendation right away.\n"
                                    "2. Plain Why: Explain the reason in simple, everyday words.\n"
                                    "3. Next Step & Check: State what happens next and ask to confirm."
                                ),
                                "visual_diagram_code": (
                                    "1. Bottom Line (Sentence 1) --> 2. Plain Reason --> 3. Next Step & Confirmation"
                                ),
                                "step_by_step_guide": (
                                    "1. Identify the single conclusion your listener needs first.\n"
                                    "2. Speak that conclusion in sentence one before giving background details.\n"
                                    "3. Pair any technical word with a simple everyday comparison."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Burying the Lead): Long backstory before stating the answer.\n"
                                    "- TRAP (Jargon Overload): Unexplained terms that confuse non-specialists."
                                ),
                                "real_life_scenario": (
                                    "Explaining a fault diagnosis, schedule change, or solution clearly to a client or supervisor."
                                ),
                                "practice_activity": (
                                    "Rewrite two technical explanations into a 3-sentence BLUF format and speak them aloud."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'We can restore full power today in one hour by replacing the worn connector for twelve thousand naira. Does that timing work for you?'"
                                ),
                                "reflection_prompt": (
                                    "Where do you tend to bury your main point in long background explanations?"
                                ),
                                "checkpoint_questions": (
                                    "1. What goes in sentence one of a BLUF response?\n"
                                    "2. How should you explain technical terms to a general listener?"
                                ),
                            },
                            {
                                "order": 4,
                                "title": "Lesson 4: Active Listening, Paraphrasing & Accurate Questioning",
                                "estimated_minutes": 30,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Listen to the full point without interrupting.\n"
                                    "- Paraphrase what you heard in your own words before answering.\n"
                                    "- Ask focused questions one at a time."
                                ),
                                "why_it_matters": (
                                    "Accurate listening prevents wrong assumptions, wasted effort, and repeated explanations."
                                ),
                                "core_explanation": (
                                    "1. Listen & Pause: Let the speaker finish, then pause 1 second.\n"
                                    "2. Paraphrase: Summarize the key requirement back clearly.\n"
                                    "3. Ask One Question: Clarify missing details cleanly without stacking questions."
                                ),
                                "visual_diagram_code": (
                                    "Listen Completely --> 1-Sec Pause --> Paraphrase Back --> Ask 1 Clear Question"
                                ),
                                "step_by_step_guide": (
                                    "1. Note key facts while someone explains a task or problem.\n"
                                    "2. Summarize their goal and deadline in one sentence.\n"
                                    "3. Ask a single targeted question to confirm details."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Interrupting): Cutting in before hearing the full constraint.\n"
                                    "- TRAP (Stacked Questions): Asking three questions in one breath."
                                ),
                                "real_life_scenario": (
                                    "Taking client requirements or receiving instructions from a team lead."
                                ),
                                "practice_activity": (
                                    "Practice paraphrasing a 45-second spoken request in 15 seconds and asking one clarifying question."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'To make sure I have it right, you need this ready tomorrow morning and a brief summary before two PM. Did I miss anything?'"
                                ),
                                "reflection_prompt": (
                                    "How often do you interrupt or plan your reply before the other person finishes?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why paraphrase before proposing a solution?\n"
                                    "2. What is wrong with asking multiple questions at once?"
                                ),
                            },
                        ],
                    },
                ],
            },
            # =================================================================
            # TIER 2: WORKPLACE INFLUENCE (4 LESSONS — INTERVIEWS, CLIENTS, TEAMS)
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
                        "Build workplace confidence across 4 practical lessons: 60-second STAR interview answers, "
                        "quotes and objection handling, crisp team handovers, and plain-language alignment."
                    ),
                    "communication_focus": (
                        "1. Structured 60-second STAR responses highlighting personal ownership and results.\n"
                        "2. Calm price, scope, and objection handling.\n"
                        "3. Crisp shift handovers and status updates.\n"
                        "4. Aligning mixed-background teams around clear next actions."
                    ),
                    "required_tools": (
                        "Voice/Video Recorder, Notebook, Sample Interview Prompts & Service Scope Notes"
                    ),
                    "safety_guidelines": (
                        "1. State accurate capabilities, timelines, and safety standards without exaggeration.\n"
                        "2. Confirm agreements and scope boundaries clearly."
                    ),
                    "field_tips_summary": (
                        "State your number or conclusion calmly, pause without rushing to over-explain, "
                        "and anchor every handover in facts and next steps."
                    ),
                    "course_glossary_overview": (
                        "STAR Method, Scope Boundary, Value Framing, Acknowledge-Clarify-Resolve, and Handover Brief."
                    ),
                    "is_featured": True,
                },
                "modules": [
                    {
                        "order": 1,
                        "title": "Module 1: Interviews, Quotes & Calm Objection Handling",
                        "tier": "tier_2",
                        "summary": "STAR answers, pricing clarity, and steady responses to pushback.",
                        "lessons": [
                            {
                                "order": 5,
                                "title": "Lesson 5: Mastering the 60-Second STAR Answer",
                                "estimated_minutes": 35,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Structure behavioral and problem-solving answers using Situation, Task, Action, Result.\n"
                                    "- Keep responses crisp (around 60 seconds) with concrete results.\n"
                                    "- Clearly state your own actions ('I...') alongside team context."
                                ),
                                "why_it_matters": (
                                    "Employers look for clear evidence of what you actually did and what changed as a result."
                                ),
                                "core_explanation": (
                                    "1. Situation & Task: Set the scene and goal briefly.\n"
                                    "2. Action: Explain the specific steps you took.\n"
                                    "3. Result: Share the measurable outcome or improvement."
                                ),
                                "visual_diagram_code": (
                                    "Situation (Brief) --> Task (Goal) --> Action (Your Steps) --> Result (Outcome)"
                                ),
                                "step_by_step_guide": (
                                    "1. Choose a real problem you solved.\n"
                                    "2. Outline 1 short point for each STAR element.\n"
                                    "3. Time yourself speaking it aloud in roughly 60 seconds."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Long Setup): Spending 45 seconds on background before the action.\n"
                                    "- TRAP (Missing Result): Stopping before stating the outcome."
                                ),
                                "real_life_scenario": (
                                    "Answering 'Tell me about a challenge you resolved' in a job or apprenticeship interview."
                                ),
                                "practice_activity": (
                                    "Record a 60-second STAR answer about solving a practical problem under pressure."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'I isolated the fault step by step, verified safety checks, and cut turnaround time without repeating the issue.'"
                                ),
                                "reflection_prompt": (
                                    "Do you spend too much time on background and too little on your concrete result?"
                                ),
                                "checkpoint_questions": (
                                    "1. What are the four letters of STAR?\n"
                                    "2. Why state your specific Action clearly?"
                                ),
                            },
                            {
                                "order": 6,
                                "title": "Lesson 6: Explaining Quotes, Scope & Objections Calmly",
                                "estimated_minutes": 35,
                                "is_free_preview": False,
                                "learning_objectives": (
                                    "- State prices, timelines, and scope calmly without apologizing.\n"
                                    "- Pause silently after giving a figure instead of talking yourself down.\n"
                                    "- Respond to pushback with Acknowledge, Clarify, Resolve."
                                ),
                                "why_it_matters": (
                                    "Hesitant pricing or defensive replies weaken trust even when your work quality is high."
                                ),
                                "core_explanation": (
                                    "1. State the quote/scope clearly and pause.\n"
                                    "2. Acknowledge the listener's concern calmly.\n"
                                    "3. Clarify value/safety and offer clear options."
                                ),
                                "visual_diagram_code": (
                                    "Clear Quote & Pause --> Acknowledge --> Clarify Scope --> Resolve with Options"
                                ),
                                "step_by_step_guide": (
                                    "1. Write a clear summary of deliverables, timeline, and fee.\n"
                                    "2. Speak the price calmly and hold a 2-second pause.\n"
                                    "3. Practice a calm reply to a cost or schedule objection."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Apologizing for Fair Pricing): Sounding guilty invites unnecessary discounts.\n"
                                    "- TRAP (Cutting Safety): Never drop required checks just to lower a price."
                                ),
                                "real_life_scenario": (
                                    "Discussing service rates or project scope with a client or partner."
                                ),
                                "practice_activity": (
                                    "Record yourself stating a quote and handling a 'That is more than I expected' objection."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'I understand wanting to manage costs. That rate covers full preparation, quality materials, and testing so the result lasts.'"
                                ),
                                "reflection_prompt": (
                                    "How do you feel right after stating a price or boundary out loud?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why pause after stating a price?\n"
                                    "2. How do you protect standards when handling an objection?"
                                ),
                            },
                        ],
                    },
                    {
                        "order": 2,
                        "title": "Module 2: Handovers, Status Updates & Team Alignment",
                        "tier": "tier_2",
                        "summary": "Briefing teammates, handing over tasks cleanly, and aligning mixed audiences.",
                        "lessons": [
                            {
                                "order": 7,
                                "title": "Lesson 7: Concise Status Updates & Shift Handovers",
                                "estimated_minutes": 35,
                                "is_free_preview": False,
                                "learning_objectives": (
                                    "- Deliver crisp status updates covering Done, Blockers, and Next Action.\n"
                                    "- Hand over tasks cleanly so teammates or successors do not start blind.\n"
                                    "- Flag risks early rather than waiting until deadlines pass."
                                ),
                                "why_it_matters": (
                                    "Clean handovers keep teams moving smoothly across shifts, projects, and busy schedules."
                                ),
                                "core_explanation": (
                                    "Use the D-B-N brief:\n"
                                    "1. Done: What is completed and verified.\n"
                                    "2. Blockers/Risks: What is pending, delayed, or needs attention.\n"
                                    "3. Next Action: The exact next step and who owns it."
                                ),
                                "visual_diagram_code": (
                                    "Completed & Verified --> Current Blockers/Risks --> Exact Next Step & Owner"
                                ),
                                "step_by_step_guide": (
                                    "1. List what is finished, what is blocked, and what comes next.\n"
                                    "2. Deliver the update in under 60 seconds.\n"
                                    "3. Confirm the immediate next action before wrapping up."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Hiding Blockers): Waiting until the last minute to report a delay.\n"
                                    "- TRAP (Vague 'In Progress'): Saying 'working on it' without status or next step."
                                ),
                                "real_life_scenario": (
                                    "Handing over a task at the end of a shift or updating a project lead."
                                ),
                                "practice_activity": (
                                    "Record a 45-second status update using Done, Blockers, and Next Action."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'Part one is complete and tested. We are waiting on one item before final sign-off, so the next step is confirming delivery by noon.'"
                                ),
                                "reflection_prompt": (
                                    "What detail do people most often leave out when handing off work?"
                                ),
                                "checkpoint_questions": (
                                    "1. What three items anchor a clear status update?\n"
                                    "2. Why report risks early?"
                                ),
                            },
                            {
                                "order": 8,
                                "title": "Lesson 8: Plain-Language Alignment Across Diverse Listeners",
                                "estimated_minutes": 35,
                                "is_free_preview": False,
                                "learning_objectives": (
                                    "- Adapt examples and vocabulary to match the listener's background.\n"
                                    "- Check shared understanding without sounding patronizing.\n"
                                    "- Summarize decisions clearly before ending a discussion."
                                ),
                                "why_it_matters": (
                                    "People from different roles, ages, or backgrounds interpret the same words differently "
                                    "unless alignment is made explicit."
                                ),
                                "core_explanation": (
                                    "1. Read the room: Match depth to what the listener needs to decide or do.\n"
                                    "2. Use concrete analogies: Connect unfamiliar ideas to everyday life.\n"
                                    "3. Close with alignment: Restate agreed decisions and next steps."
                                ),
                                "visual_diagram_code": (
                                    "Audience Check --> Everyday Analogy --> Shared Summary --> Clear Next Step"
                                ),
                                "step_by_step_guide": (
                                    "1. Identify who is listening and what decision they need to make.\n"
                                    "2. Replace insider shorthand with clear, everyday phrasing.\n"
                                    "3. End by summarizing what everyone agreed to do."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Insider Shorthand): Assuming everyone knows internal terms or shortcuts.\n"
                                    "- TRAP (Talking Down): Keeping clarity respectful, natural, and direct."
                                ),
                                "real_life_scenario": (
                                    "Aligning teammates, clients, or community members on a shared plan."
                                ),
                                "practice_activity": (
                                    "Explain a rule, process, or plan simply to a listener unfamiliar with the details, then ask them to restate the key point."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'To bring everyone on the same page, here is the simple plan we agreed on, starting with what happens first today.'"
                                ),
                                "reflection_prompt": (
                                    "How do you adjust your explanation when speaking with someone outside your specialty?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why tailor depth to the listener?\n"
                                    "2. How should a group discussion wrap up?"
                                ),
                            },
                        ],
                    },
                ],
            },
            # =================================================================
            # TIER 3: LEADERSHIP & PUBLIC SPEAKING (4 LESSONS)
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
                        "Develop commanding presence across 4 advanced lessons: structuring talks, "
                        "SBI feedback, persuasive alignment, and coaching/teaching others."
                    ),
                    "communication_focus": (
                        "1. Structuring talks with a clear hook, signposted points, and call to action.\n"
                        "2. Delivering objective, respectful feedback using Situation-Behavior-Impact (SBI).\n"
                        "3. Persuading stakeholders calmly with evidence and clear trade-offs.\n"
                        "4. Coaching and teaching learners through demonstration and Teach-Back."
                    ),
                    "required_tools": (
                        "Camera/Phone for Posture & Delivery Review, Timer, Key-Point Outline Cards"
                    ),
                    "safety_guidelines": (
                        "1. Keep feedback constructive, objective, and respectful—never personal or humiliating.\n"
                        "2. Verify safety and comprehension before delegating critical tasks."
                    ),
                    "field_tips_summary": (
                        "Stand tall, pause between main points, keep language constructive, "
                        "and end every talk or coaching session with a clear next action."
                    ),
                    "course_glossary_overview": (
                        "Executive Presence, Signposting, Call to Action, SBI Feedback, and Teach-Back Coaching."
                    ),
                    "is_featured": False,
                },
                "modules": [
                    {
                        "order": 1,
                        "title": "Module 1: Public Speaking & Constructive Feedback",
                        "tier": "tier_3",
                        "summary": "Structured presentations and objective SBI feedback conversations.",
                        "lessons": [
                            {
                                "order": 9,
                                "title": "Lesson 9: Structuring a High-Impact 5-Minute Presentation",
                                "estimated_minutes": 40,
                                "is_free_preview": True,
                                "learning_objectives": (
                                    "- Hook listeners early with a clear problem or outcome.\n"
                                    "- Organize the talk into signposted points with concrete examples.\n"
                                    "- Finish with a strong Call to Action instead of trailing off."
                                ),
                                "why_it_matters": (
                                    "Structured talks hold attention and turn ideas into action whether speaking to "
                                    "a small team, a classroom, or a wider audience."
                                ),
                                "core_explanation": (
                                    "1. Hook: Open with a relatable problem or meaningful outcome.\n"
                                    "2. Roadmap & Points: Signpost your main points clearly.\n"
                                    "3. Close & CTA: Summarize the takeaway and name the action."
                                ),
                                "visual_diagram_code": (
                                    "Hook --> Signposted Main Points --> Concrete Example --> Clear Call to Action"
                                ),
                                "step_by_step_guide": (
                                    "1. Write brief keyword bullets rather than reading a dense script.\n"
                                    "2. Practice standing or speaking with clear pauses between points.\n"
                                    "3. Deliver a firm closing line with a specific call to action."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Reading Word-for-Word): Losing eye contact and natural vocal energy.\n"
                                    "- TRAP (Fading Out): Ending weakly without a clear call to action."
                                ),
                                "real_life_scenario": (
                                    "Presenting a proposal, workshop overview, or community update."
                                ),
                                "practice_activity": (
                                    "Deliver a 3-to-5-minute talk from short bullet notes and review your pacing and ending."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'Clear structure turns good ideas into shared action. Pick one step to apply today and share what you learned.'"
                                ),
                                "reflection_prompt": (
                                    "How do you usually transition from your main points into your closing remarks?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why use short bullet prompts instead of reading a full script?\n"
                                    "2. What makes a closing Call to Action effective?"
                                ),
                            },
                            {
                                "order": 10,
                                "title": "Lesson 10: Constructive Feedback & Coaching (SBI Model)",
                                "estimated_minutes": 40,
                                "is_free_preview": False,
                                "learning_objectives": (
                                    "- Deliver feedback calmly using Situation, Behavior, Impact.\n"
                                    "- Separate observable facts from character labels.\n"
                                    "- Guide improvement through a practical next step."
                                ),
                                "why_it_matters": (
                                    "Clear, objective feedback fixes issues early while preserving trust and dignity."
                                ),
                                "core_explanation": (
                                    "1. Situation: State when and where it happened.\n"
                                    "2. Behavior: Describe observable actions without harsh labels.\n"
                                    "3. Impact: Explain the practical effect on work or safety."
                                ),
                                "visual_diagram_code": (
                                    "Situation (When/Where) --> Behavior (Observable Fact) --> Impact --> Constructive Next Step"
                                ),
                                "step_by_step_guide": (
                                    "1. Pick one specific behavior that needs adjustment.\n"
                                    "2. State the Situation, Behavior, and Impact calmly.\n"
                                    "3. Invite a constructive fix for next time."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Personal Labels): Calling someone careless instead of describing the action.\n"
                                    "- TRAP (Public Embarrassment): Correcting issues in front of others when private is better."
                                ),
                                "real_life_scenario": (
                                    "Addressing a missed step, late update, or quality gap with a colleague or trainee."
                                ),
                                "practice_activity": (
                                    "Write and speak a 3-part SBI feedback script for a realistic workplace or team scenario."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'In this morning's handover, when the checklist wasn't completed before closing, it slowed down the next step. Let's check it together before finishing next time.'"
                                ),
                                "reflection_prompt": (
                                    "How does focusing on observable behavior change the tone of difficult feedback?"
                                ),
                                "checkpoint_questions": (
                                    "1. What do S, B, and I stand for?\n"
                                    "2. Why avoid character labels during feedback?"
                                ),
                            },
                        ],
                    },
                    {
                        "order": 2,
                        "title": "Module 2: Persuasion, Alignment & Coaching Others",
                        "tier": "tier_3",
                        "summary": "Winning buy-in calmly and teaching skills so others succeed independently.",
                        "lessons": [
                            {
                                "order": 11,
                                "title": "Lesson 11: Persuasive Proposals & Calm Alignment",
                                "estimated_minutes": 40,
                                "is_free_preview": False,
                                "learning_objectives": (
                                    "- Frame proposals around shared goals, benefits, and realistic trade-offs.\n"
                                    "- Address concerns calmly without becoming defensive.\n"
                                    "- Summarize agreements and ownership clearly."
                                ),
                                "why_it_matters": (
                                    "Persuasion works best when listeners see how a recommendation solves a shared priority "
                                    "with clear, honest trade-offs."
                                ),
                                "core_explanation": (
                                    "1. Shared Goal: Start with what both sides care about.\n"
                                    "2. Clear Proposal & Trade-Off: State the recommendation and honest pros/cons.\n"
                                    "3. Action & Check-In: Confirm next steps and review points."
                                ),
                                "visual_diagram_code": (
                                    "Shared Goal --> Clear Recommendation --> Honest Trade-Offs --> Agreed Next Step"
                                ),
                                "step_by_step_guide": (
                                    "1. State the shared goal in one sentence.\n"
                                    "2. Present your recommendation and one practical trade-off.\n"
                                    "3. Ask what questions or concerns remain."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Hiding Trade-Offs): Pretending there are zero costs or risks.\n"
                                    "- TRAP (Arguing): Pushing harder instead of listening to the real concern."
                                ),
                                "real_life_scenario": (
                                    "Proposing a new workflow, schedule, or resource plan to decision-makers."
                                ),
                                "practice_activity": (
                                    "Practice presenting a 60-second proposal with one clear benefit and one honest trade-off."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'To protect quality and hit our deadline, I recommend starting with this first phase today and reviewing progress Friday.'"
                                ),
                                "reflection_prompt": (
                                    "How does stating trade-offs openly affect credibility when proposing a change?"
                                ),
                                "checkpoint_questions": (
                                    "1. Why connect a proposal to a shared goal early?\n"
                                    "2. What happens when you hide trade-offs upfront?"
                                ),
                            },
                            {
                                "order": 12,
                                "title": "Lesson 12: Coaching & Teaching Others Through Teach-Back",
                                "estimated_minutes": 40,
                                "is_free_preview": False,
                                "learning_objectives": (
                                    "- Break a skill into small, clear steps when teaching someone else.\n"
                                    "- Use Teach-Back to verify real understanding before stepping back.\n"
                                    "- Reinforce progress with specific, encouraging feedback."
                                ),
                                "why_it_matters": (
                                    "True mastery includes helping others learn clearly—Teach-Back catches gaps early "
                                    "before mistakes happen on the job."
                                ),
                                "core_explanation": (
                                    "1. Show & Explain Simply: Demonstrate one step at a time.\n"
                                    "2. Have Them Try & Teach Back: Ask the learner to explain or do it.\n"
                                    "3. Reinforce Specifics: Highlight what went well and refine the next step."
                                ),
                                "visual_diagram_code": (
                                    "Clear Step Demo --> Guided Practice --> Learner Teach-Back --> Specific Reinforcement"
                                ),
                                "step_by_step_guide": (
                                    "1. Pick a skill or routine you know well.\n"
                                    "2. Explain it in 3 short steps without rushing.\n"
                                    "3. Ask the learner to explain back the key steps in their own words."
                                ),
                                "safety_and_traps": (
                                    "- TRAP (Overloading at Once): Dumping ten steps in one rush.\n"
                                    "- TRAP (Asking 'Do You Understand?'): Most learners say 'yes' even when unsure."
                                ),
                                "real_life_scenario": (
                                    "Mentoring a new team member, junior colleague, or student."
                                ),
                                "practice_activity": (
                                    "Teach a 2-minute mini-lesson to someone and ask them to walk you through the main steps back."
                                ),
                                "speaking_exercise": (
                                    "Say aloud: 'Instead of asking if that makes sense, walk me through the first two steps in your own words so we know we are ready.'"
                                ),
                                "reflection_prompt": (
                                    "Why is asking someone to explain back more reliable than asking 'Do you understand?'"
                                ),
                                "checkpoint_questions": (
                                    "1. Why avoid ending instruction with only 'Do you understand?'?\n"
                                    "2. How does Teach-Back strengthen learner confidence?"
                                ),
                            },
                        ],
                    },
                ],
            },
        ]

        total_courses = 0
        total_lessons = 0

        with transaction.atomic():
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

        # Auto-populate translations unless the caller opts out.
        if options["skip_translate"]:
            self.stdout.write(
                self.style.WARNING(
                    "--skip-translate given: leaving non-English columns empty."
                )
            )
            return

        self.stdout.write(
            self.style.NOTICE(
                "\nNow translating Articulation content into fr, ar, sw, ig, es, pt..."
            )
        )
        call_command("translate_articulation_content")