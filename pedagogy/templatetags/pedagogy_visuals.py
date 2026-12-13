import re
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.simple_tag
def render_subject_diagram(course, lesson):
    """Generates a crisp, subject-aligned instructional SVG diagram from course slug/pillar."""
    slug = (getattr(course, "slug", "") or "").lower()
    title = (getattr(lesson, "title", "") or getattr(course, "title", "") or "").upper()

    if "biology" in slug or "science" in slug and "cell" in title.lower():
        svg = """
        <svg viewBox="0 0 640 220" class="w-100 rounded border bg-white p-2" role="img" aria-label="Cell & Osmosis Diagram">
          <rect x="15" y="15" width="280" height="190" rx="18" fill="#e8f5e9" stroke="#2e7d32" stroke-width="4"/>
          <rect x="27" y="27" width="256" height="166" rx="12" fill="#f1f8e9" stroke="#558b2f" stroke-width="2" stroke-dasharray="6,3"/>
          <ellipse cx="155" cy="110" rx="68" ry="42" fill="#b3e5fc" stroke="#0277bd" stroke-width="2"/>
          <circle cx="82" cy="72" r="22" fill="#ffccbc" stroke="#d84315" stroke-width="2"/>
          <ellipse cx="222" cy="148" rx="28" ry="14" fill="#ffe082" stroke="#ef6c00" stroke-width="2"/>
          <text x="155" y="114" font-size="12" font-weight="bold" text-anchor="middle" fill="#01579b">Large Central Vacuole</text>
          <text x="82" y="76" font-size="11" font-weight="bold" text-anchor="middle" fill="#bf360c">Nucleus</text>
          <text x="222" y="152" font-size="10" font-weight="bold" text-anchor="middle" fill="#e65100">Mitochondrion</text>
          <text x="155" y="200" font-size="11" font-weight="bold" text-anchor="middle" fill="#1b5e20">Plant Cell (Cell Wall + Membrane)</text>

          <line x1="320" y1="20" x2="320" y2="200" stroke="#cfd8dc" stroke-width="2"/>
          <text x="480" y="34" font-size="13" font-weight="bold" text-anchor="middle" fill="#0d47a1">Osmosis Across Selectively Permeable Membrane</text>
          <rect x="355" y="55" width="250" height="115" rx="10" fill="#e3f2fd" stroke="#1565c0" stroke-width="2"/>
          <line x1="480" y1="55" x2="480" y2="170" stroke="#d32f2f" stroke-width="3" stroke-dasharray="8,5"/>
          <text x="415" y="95" font-size="11" font-weight="bold" text-anchor="middle" fill="#0d47a1">High Water Potential</text>
          <text x="415" y="112" font-size="10" text-anchor="middle" fill="#1565c0">(Dilute / Hypotonic)</text>
          <text x="545" y="95" font-size="11" font-weight="bold" text-anchor="middle" fill="#0d47a1">Low Water Potential</text>
          <text x="545" y="112" font-size="10" text-anchor="middle" fill="#1565c0">(Concentrated)</text>
          <path d="M 435 138 L 520 138" stroke="#2e7d32" stroke-width="3" marker-end="url(#arrow)"/>
          <text x="480" y="156" font-size="11" font-weight="bold" text-anchor="middle" fill="#1b5e20">Net H₂O Movement →</text>
        </svg>"""
    elif "chemistry" in slug:
        svg = """
        <svg viewBox="0 0 640 220" class="w-100 rounded border bg-white p-2" role="img" aria-label="Titration and Mole Formula Diagram">
          <rect x="75" y="18" width="24" height="115" rx="3" fill="#e1f5fe" stroke="#0277bd" stroke-width="2"/>
          <polygon points="75,133 99,133 87,150" fill="#0288d1"/>
          <line x1="75" y1="45" x2="99" y2="45" stroke="#01579b" stroke-width="2"/>
          <text x="112" y="49" font-size="11" font-weight="bold" fill="#01579b">Initial Burette Reading (0.00 cm³)</text>
          <text x="112" y="88" font-size="11" fill="#0277bd">Acid Titrant (Cₐ, Vₐ)</text>
          <polygon points="62,162 112,162 126,204 48,204" fill="#fce4ec" stroke="#c2185b" stroke-width="2"/>
          <text x="140" y="190" font-size="11" font-weight="bold" fill="#880e4f">Conical Flask: Base (Cᵦ, Vᵦ) + Indicator</text>

          <rect x="360" y="26" width="255" height="168" rx="12" fill="#f3e5f5" stroke="#6a1b9a" stroke-width="2"/>
          <text x="487" y="54" font-size="13" font-weight="bold" text-anchor="middle" fill="#4a148c">WAEC Volumetric &amp; Mole Equations</text>
          <text x="487" y="86" font-size="14" font-weight="bold" text-anchor="middle" fill="#1a237e">(Cₐ × Vₐ) / (Cᵦ × Vᵦ) = nₐ / nᵦ</text>
          <text x="487" y="118" font-size="12" text-anchor="middle" fill="#311b92">Moles (n) = Mass (g) ÷ Molar Mass (g/mol)</text>
          <text x="487" y="146" font-size="12" text-anchor="middle" fill="#311b92">Gas Volume at STP = n × 22.4 dm³</text>
          <text x="487" y="174" font-size="11" font-weight="bold" text-anchor="middle" fill="#6a1b9a">Record concordant titres to 2 decimal places</text>
        </svg>"""
    elif "physics" in slug or "electricity" in slug or "solar" in slug:
        svg = """
        <svg viewBox="0 0 640 220" class="w-100 rounded border bg-white p-2" role="img" aria-label="Circuit and Physics Vector Diagram">
          <rect x="30" y="25" width="270" height="170" rx="12" fill="#fffde7" stroke="#f57f17" stroke-width="2"/>
          <text x="165" y="48" font-size="13" font-weight="bold" text-anchor="middle" fill="#e65100">Series-Parallel &amp; Solar PV Safety Order</text>
          <rect x="52" y="68" width="95" height="44" rx="6" fill="#e8f5e9" stroke="#2e7d32" stroke-width="2"/>
          <text x="99" y="94" font-size="11" font-weight="bold" text-anchor="middle" fill="#1b5e20">1. Battery Bank</text>
          <rect x="182" y="68" width="98" height="44" rx="6" fill="#e3f2fd" stroke="#1565c0" stroke-width="2"/>
          <text x="231" y="94" font-size="11" font-weight="bold" text-anchor="middle" fill="#0d47a1">2. MPPT Controller</text>
          <path d="M 147 90 L 182 90" stroke="#2e7d32" stroke-width="3"/>
          <rect x="115" y="135" width="105" height="42" rx="6" fill="#fff3e0" stroke="#ef6c00" stroke-width="2"/>
          <text x="167" y="160" font-size="11" font-weight="bold" text-anchor="middle" fill="#e65100">3. Solar PV Array</text>
          <path d="M 231 112 L 231 156 L 220 156" stroke="#ef6c00" stroke-width="2" stroke-dasharray="5,3"/>

          <rect x="330" y="25" width="280" height="170" rx="12" fill="#eceff1" stroke="#37474f" stroke-width="2"/>
          <text x="470" y="52" font-size="13" font-weight="bold" text-anchor="middle" fill="#263238">Core Physics &amp; Electrical Laws</text>
          <text x="470" y="84" font-size="13" font-weight="bold" text-anchor="middle" fill="#0d47a1">V = I × R   |   P = I × V = I²R</text>
          <text x="470" y="114" font-size="12" text-anchor="middle" fill="#37474f">v = u + at   |   s = ut + ½at²</text>
          <text x="470" y="144" font-size="12" text-anchor="middle" fill="#37474f">Wave Speed: v = f × λ</text>
          <text x="470" y="174" font-size="11" font-weight="bold" text-anchor="middle" fill="#b71c1c">Always isolate power &amp; check SI units first</text>
        </svg>"""
    elif "economics" in slug or "commerce" in slug or "accounting" in slug or "business" in slug or "marketing" in slug:
        svg = """
        <svg viewBox="0 0 640 220" class="w-100 rounded border bg-white p-2" role="img" aria-label="Supply Demand and Accounting Balance Diagram">
          <line x1="65" y1="25" x2="65" y2="185" stroke="#263238" stroke-width="2"/>
          <line x1="65" y1="185" x2="285" y2="185" stroke="#263238" stroke-width="2"/>
          <line x1="85" y1="45" x2="255" y2="165" stroke="#c62828" stroke-width="3"/>
          <line x1="85" y1="165" x2="255" y2="45" stroke="#2e7d32" stroke-width="3"/>
          <circle cx="170" cy="105" r="5" fill="#0d47a1"/>
          <line x1="65" y1="105" x2="170" y2="105" stroke="#0d47a1" stroke-dasharray="4,4"/>
          <line x1="170" y1="105" x2="170" y2="185" stroke="#0d47a1" stroke-dasharray="4,4"/>
          <text x="42" y="108" font-size="11" font-weight="bold" fill="#0d47a1">P*</text>
          <text x="165" y="202" font-size="11" font-weight="bold" fill="#0d47a1">Q*</text>
          <text x="260" y="45" font-size="11" font-weight="bold" fill="#2e7d32">S</text>
          <text x="260" y="172" font-size="11" font-weight="bold" fill="#c62828">D</text>
          <text x="175" y="22" font-size="12" font-weight="bold" text-anchor="middle" fill="#263238">Market Equilibrium (P*, Q*)</text>

          <rect x="330" y="25" width="280" height="170" rx="12" fill="#e8eaf6" stroke="#283593" stroke-width="2"/>
          <text x="470" y="52" font-size="13" font-weight="bold" text-anchor="middle" fill="#1a237e">Double-Entry &amp; Accounting Equation</text>
          <text x="470" y="84" font-size="13" font-weight="bold" text-anchor="middle" fill="#0d47a1">Assets = Capital + Liabilities</text>
          <line x1="350" y1="102" x2="590" y2="102" stroke="#3949ab" stroke-width="2"/>
          <line x1="470" y1="102" x2="470" y2="180" stroke="#3949ab" stroke-width="2"/>
          <text x="410" y="124" font-size="12" font-weight="bold" text-anchor="middle" fill="#1b5e20">DEBIT (Dr)</text>
          <text x="410" y="146" font-size="10" text-anchor="middle" fill="#263238">Assets • Expenses • Receipts</text>
          <text x="530" y="124" font-size="12" font-weight="bold" text-anchor="middle" fill="#b71c1c">CREDIT (Cr)</text>
          <text x="530" y="146" font-size="10" text-anchor="middle" fill="#263238">Liabilities • Income • Payments</text>
        </svg>"""
    elif "math" in slug or "further" in slug or "technical" in slug:
        svg = """
        <svg viewBox="0 0 640 220" class="w-100 rounded border bg-white p-2" role="img" aria-label="Geometry Trigonometry and Projection Diagram">
          <polygon points="75,175 245,175 245,55" fill="#e3f2fd" stroke="#1565c0" stroke-width="3"/>
          <rect x="230" y="160" width="15" height="15" fill="none" stroke="#1565c0" stroke-width="2"/>
          <text x="160" y="193" font-size="11" font-weight="bold" text-anchor="middle" fill="#0d47a1">Adjacent (b)</text>
          <text x="268" y="120" font-size="11" font-weight="bold" fill="#0d47a1">Opposite (a)</text>
          <text x="135" y="105" font-size="11" font-weight="bold" fill="#c62828">Hypotenuse (c)</text>
          <text x="110" y="167" font-size="12" font-weight="bold" fill="#1b5e20">θ</text>
          <text x="165" y="28" font-size="12" font-weight="bold" text-anchor="middle" fill="#263238">Pythagoras: a² + b² = c²</text>

          <rect x="330" y="25" width="280" height="170" rx="12" fill="#f1f8e9" stroke="#33691e" stroke-width="2"/>
          <text x="470" y="52" font-size="13" font-weight="bold" text-anchor="middle" fill="#1b5e20">Trigonometry &amp; Projection Rules</text>
          <text x="470" y="84" font-size="12" font-weight="bold" text-anchor="middle" fill="#0d47a1">sin θ = Opp/Hyp  |  cos θ = Adj/Hyp  |  tan θ = Opp/Adj</text>
          <text x="470" y="116" font-size="12" text-anchor="middle" fill="#263238">Quadratic: x = [−b ± √(b² − 4ac)] / 2a</text>
          <text x="470" y="146" font-size="12" text-anchor="middle" fill="#263238">1st Angle Projection: Plan sits BELOW Front</text>
          <text x="470" y="174" font-size="11" font-weight="bold" text-anchor="middle" fill="#33691e">Show full step-by-step working for full marks</text>
        </svg>"""
    else:
        svg = f"""
        <svg viewBox="0 0 640 165" class="w-100 rounded border bg-white p-2" role="img" aria-label="4-Stage Syllabus Mastery Blueprint">
          <text x="320" y="28" font-size="13" font-weight="bold" text-anchor="middle" fill="#0d47a1">SkillsContinua 4-Step Exam &amp; Articulation Mastery Workflow</text>
          <rect x="25" y="52" width="132" height="82" rx="10" fill="#e3f2fd" stroke="#1565c0" stroke-width="2"/>
          <text x="91" y="86" font-size="11" font-weight="bold" text-anchor="middle" fill="#0d47a1">1. Core Concept</text>
          <text x="91" y="106" font-size="10" text-anchor="middle" fill="#37474f">Syllabus Principles</text>

          <rect x="177" y="52" width="132" height="82" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="2"/>
          <text x="243" y="86" font-size="11" font-weight="bold" text-anchor="middle" fill="#1b5e20">2. Step-by-Step</text>
          <text x="243" y="106" font-size="10" text-anchor="middle" fill="#37474f">Worked Method</text>

          <rect x="329" y="52" width="132" height="82" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="2"/>
          <text x="395" y="86" font-size="11" font-weight="bold" text-anchor="middle" fill="#e65100">3. Articulation</text>
          <text x="395" y="106" font-size="10" text-anchor="middle" fill="#37474f">Oral &amp; Diction Drill</text>

          <rect x="481" y="52" width="134" height="82" rx="10" fill="#f3e5f5" stroke="#6a1b9a" stroke-width="2"/>
          <text x="548" y="86" font-size="11" font-weight="bold" text-anchor="middle" fill="#4a148c">4. Exam Check</text>
          <text x="548" y="106" font-size="10" text-anchor="middle" fill="#37474f">Self-Grading Quiz</text>
        </svg>"""
    return mark_safe(svg)


@register.filter
def parse_checkpoint_quiz(raw_text):
    """Parses 'Q1. ... A) ... B) ... C) ... D) ... Answer: X - Explanation' into structured dicts."""
    if not raw_text:
        return []
    blocks = re.split(r"\n\s*\n", raw_text.strip())
    questions = []
    for idx, block in enumerate(blocks, start=1):
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if len(lines) < 3:
            continue
        q_text = lines[0]
        options = []
        answer_letter = ""
        explanation = ""
        for ln in lines[1:]:
            opt_match = re.match(r"^([A-D])\)\s*(.+)$", ln)
            ans_match = re.match(r"^Answer:\s*([A-D])\s*[-–:]?\s*(.*)$", ln, re.IGNORECASE)
            if opt_match:
                options.append({"letter": opt_match.group(1).upper(), "text": opt_match.group(2)})
            elif ans_match:
                answer_letter = ans_match.group(1).upper()
                explanation = ans_match.group(2).strip()
        if options and answer_letter:
            questions.append({
                "number": idx,
                "question": q_text,
                "options": options,
                "answer": answer_letter,
                "explanation": explanation,
            })
    return questions
