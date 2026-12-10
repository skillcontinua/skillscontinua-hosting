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
    help = "Seeds the 3-Tier Digital Bookkeeping, POS Operations & Micro-Enterprise Accounting Track."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = TradeCategory.objects.update_or_create(
            slug="digital-bookkeeping-pos-accounting",
            defaults=_filter_fields(
                TradeCategory,
                {
                    "name": "Digital Bookkeeping, POS Operations & Micro-Enterprise Accounting",
                    "description": (
                        "Practical self-employment and shop-management track covering daily cashbook recording, "
                        "POS terminal float & settlement reconciliation, FIFO stock control, landed unit-cost pricing, "
                        "debtors/creditors ledgers, and monthly Profit & Loss statements."
                    ),
                    "icon_class": "bi-calculator",
                },
            ),
        )

        tiers_spec = [
            {
                "slug": "digital-bookkeeping-pos-t1",
                "title": "Tier 1: Daily Cashbook, POS Terminal Operations & Receipt Control",
                "tier": "tier_1",
                "hours": 18,
                "description": (
                    "Master zero-leakage daily cash and POS operations for retail shops, workshops, and mobile "
                    "money/POS agent kiosks: separate business from personal money, verify real-time bank transfers, "
                    "and reconcile every shift with a balanced Z-report."
                ),
                "safety": (
                    "Financial & Fraud Prevention Controls: Never release goods or cash on a customer screenshot alone; "
                    "verify live bank settlement alerts and POS terminal approval slips; keep PINs confidential; and "
                    "lock daily cash floats in a bolted cashbox."
                ),
                "tools": (
                    "Windows PC or Android Tablet/Phone, Spreadsheet Software (LibreOffice Calc / Excel), "
                    "POS Terminal + Thermal Paper Rolls, Numbered Receipt Book, Dual-Column Cashbook"
                ),
                "field_tips": (
                    "Pay yourself a fixed weekly owner stipend instead of dipping into the shop cashbox randomly—mixing "
                    "personal and shop cash is the #1 cause of micro-enterprise collapse."
                ),
                "modules": [
                    (
                        "Module 1: Separating Business Money & Daily Cashbook Discipline",
                        [
                            (
                                "1.1 Owner Separation Rule & Opening Float Verification",
                                "Separate personal household money from enterprise working capital, count opening till float, "
                                "and record every cash inflow and outflow chronologically.",
                                "1. Count physical opening cash float before opening the shop door.\n"
                                "2. Record date, voucher number, description, Cash In, and Cash Out on every transaction.\n"
                                "3. Pay owner stipend only as a recorded expense line.\n"
                                "Trap: Taking unrecorded cash out of the drawer for personal expenses.",
                            ),
                            (
                                "1.2 POS Terminal Operations, Bank Transfer Verification & Chargeback Defense",
                                "Operate POS terminals cleanly, verify live bank settlement notifications, log POS agent "
                                "commissions/charges, and prevent fake transfer alert scams.",
                                "1. Confirm 'APPROVED' on the POS slip AND live credit alert in the business bank app.\n"
                                "2. Log gross customer amount, POS fee deduction, and net settled balance.\n"
                                "3. Keep merchant receipt copies stapled to daily batch summaries.\n"
                                "Trap: Trusting SMS alerts from unverified sender IDs or edited transfer screenshots.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: End-of-Day Z-Report Reconciliation & Variance Audit",
                        [
                            (
                                "2.1 Daily Cash & POS Reconciliation Formula",
                                "Balance physical cash + settled POS/bank inflows against expected cashbook totals and "
                                "investigate overages or shortages immediately.",
                                "1. Calculate Expected Closing Cash = Opening Float + Cash Sales - Cash Expenses.\n"
                                "2. Print POS End-of-Day batch settlement total and compare to ledger.\n"
                                "3. Document and resolve any variance before next morning's shift.\n"
                                "Trap: Carrying an unexplained cash shortage forward without investigating.",
                            ),
                            (
                                "2.2 Digital Spreadsheet Cashbook Setup (Auto-Sum & Running Balance)",
                                "Build a clean, formula-driven digital cashbook in LibreOffice Calc or Excel with automatic "
                                "running balances and daily category totals.",
                                "1. Create columns: Date, Ref#, Description, Method (Cash/POS/Transfer), Inflow, Outflow, Balance.\n"
                                "2. Enter running balance formula (=G2+E3-F3) and protect header formulas.\n"
                                "3. Export a daily PDF snapshot to USB/cloud backup.\n"
                                "Trap: Overwriting balance formulas with hardcoded numbers.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "How is Expected Closing Cash calculated at the end of a business day?",
                        "Opening Float + Cash Sales Inflows - Recorded Cash Expenses",
                        "Total POS Card Sales + Unpaid Customer Credit",
                        "Opening Float - Total Bank Transfers",
                        "Selling Price × Quantity Remaining",
                        "A",
                        "Expected Closing Cash equals Opening Float plus Cash Inflows minus documented Cash Outflows.",
                    ),
                    (
                        "What must you verify before releasing goods or cash for a bank transfer or POS payment?",
                        "Both the POS 'APPROVED' merchant receipt / approval code and live settlement in the business bank app",
                        "A customer's SMS screenshot on their phone screen",
                        "A verbal promise that the network is slow",
                        "Only the customer's phone number",
                        "A",
                        "Fake transfer screenshots and spoofed SMS messages are common; always verify live settlement in your bank app.",
                    ),
                ],
            },
            {
                "slug": "digital-bookkeeping-pos-t2",
                "title": "Tier 2: Inventory Control, Landed Cost Pricing & Profit Margin Mastery",
                "tier": "tier_2",
                "hours": 20,
                "description": (
                    "Eliminate silent stock shrinkage and underpricing: track stock movements with FIFO stock cards, "
                    "calculate true landed unit cost including transport and fuel, and set profitable retail and service prices."
                ),
                "safety": (
                    "Inventory & Data Integrity Controls: Require signed stock-in/stock-out vouchers for every warehouse "
                    "movement; conduct blind weekly physical counts; and keep 3-2-1 backups of pricing and stock sheets."
                ),
                "tools": (
                    "Spreadsheet Stock Ledger Template, Barcode/SKU Labeling System, Digital Weighing Scale / Counter, "
                    "USB Flash Drive & Cloud Backup"
                ),
                "field_tips": (
                    "Many busy shops lose money because they price items off wholesale invoice cost alone while forgetting "
                    "transport, packaging, generator fuel, and damaged units."
                ),
                "modules": [
                    (
                        "Module 1: Landed Unit Cost, Markup vs. Gross Margin & Service Pricing",
                        [
                            (
                                "1.1 Calculating True Landed Unit Cost & Break-Even Price",
                                "Include wholesale purchase price, transport/freight, loading, packaging, and wastage allowance "
                                "to compute true unit cost before setting selling prices.",
                                "1. Sum wholesale invoice + transport + packaging and divide by sellable units.\n"
                                "2. Compute Gross Profit = Selling Price - Landed Unit Cost.\n"
                                "3. Compute Gross Margin (%) = (Gross Profit / Selling Price) × 100.\n"
                                "Trap: Confusing 25% markup on cost with 25% gross margin on selling price.",
                            ),
                            (
                                "1.2 Technician & Service Trade Pricing (Labor, Parts & Overhead Recovery)",
                                "Build transparent client quotes for repair, solar, CCTV, and salon businesses that cover "
                                "parts, skilled labor hours, transport, and shop overhead.",
                                "1. Separate Parts Cost, Labor Rate, and Call-Out Transport on client estimates.\n"
                                "2. Add a 10% consumable/warranty reserve on technical installations.\n"
                                "3. Issue itemized digital quotes and receipts.\n"
                                "Trap: Quoting flat jobs without pricing travel time or replacement consumables.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: FIFO Stock Ledgers, Reorder Points & Shrinkage Audits",
                        [
                            (
                                "2.1 Digital Stock Cards & Reorder Level Formulas",
                                "Track Opening Stock, Purchases In, Sales Out, and Closing Balance per SKU, and automate "
                                "low-stock reorder alerts.",
                                "1. Set Reorder Point = (Average Daily Sales × Supplier Lead Days) + Safety Buffer.\n"
                                "2. Apply First-In, First-Out (FIFO) rotation for dated or perishable goods.\n"
                                "3. Flag any SKU where Closing Stock <= Reorder Point.\n"
                                "Trap: Ordering fast-moving items only after shelves are already empty.",
                            ),
                            (
                                "2.2 Weekly Physical Stock Count & Shrinkage Reconciliation",
                                "Compare physical shelf quantities against digital stock ledger balances to catch theft, "
                                "unrecorded sales, or supplier short-deliveries early.",
                                "1. Count top 20 high-value items physically every Saturday.\n"
                                "2. Compare Physical Count vs. Digital Balance and log variance.\n"
                                "3. Enforce dual sign-off on all supplier deliveries.\n"
                                "Trap: Skipping physical stock counts for months until working capital disappears.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "An item costs ₦8,000 landed and sells for ₦10,000. What is the Gross Margin percentage?",
                        "20% ((₦10,000 - ₦8,000) / ₦10,000 × 100)",
                        "25% (₦2,000 / ₦8,000 × 100)",
                        "80%",
                        "10%",
                        "A",
                        "Gross Margin is Gross Profit divided by Selling Price (₦2,000 / ₦10,000 = 20%), whereas 25% is the markup on cost.",
                    ),
                    (
                        "What is the formula for a safe Stock Reorder Point?",
                        "(Average Daily Sales × Supplier Lead Time in Days) + Safety Buffer Stock",
                        "Opening Stock - Total Annual Sales",
                        "Selling Price × 2",
                        "Monthly Rent / Unit Cost",
                        "A",
                        "Reorder Point ensures new stock arrives before existing stock runs out during supplier delivery lead time.",
                    ),
                ],
            },
            {
                "slug": "digital-bookkeeping-pos-t3",
                "title": "Tier 3: Micro-Enterprise Accounting, Receivables & Bank-Ready P&L Mastery",
                "tier": "tier_3",
                "hours": 22,
                "description": (
                    "Operate as a self-employed freelance bookkeeper or CFO-ready enterprise owner: manage customer "
                    "credit (receivables), supplier payables, monthly Profit & Loss statements, and tax/grant audit packs."
                ),
                "safety": (
                    "Audit Trail & Confidentiality Controls: Never alter historical closed periods without a documented "
                    "adjusting entry; encrypt client financial backups; and maintain clean invoice-to-bank audit trails."
                ),
                "tools": (
                    "Multi-Sheet Accounting Workbook (Cashbook, Sales, Expenses, Debtors/Creditors, P&L), "
                    "PDF Statement Generator, 3-2-1 Encrypted Backup Drive"
                ),
                "field_tips": (
                    "Microfinance banks, cooperative societies, and equipment grant panels approve businesses that can "
                    "present 6 months of clean, reconciled monthly Profit & Loss statements and bank deposits."
                ),
                "modules": [
                    (
                        "Module 1: Accounts Receivable (Debtors), Supplier Payables & Cashflow Forecasting",
                        [
                            (
                                "1.1 Credit Control Ledger & Aging Schedule (0–30 / 31–60 / 60+ Days)",
                                "Track credit sales and supplier bills accurately so unpaid customer IOUs never starve "
                                "daily working capital.",
                                "1. Record every credit invoice with due date, deposit paid, and balance due.\n"
                                "2. Review Aging Debtors weekly and send polite payment reminders before due dates.\n"
                                "3. Schedule supplier payments against confirmed weekly cash inflows.\n"
                                "Trap: Granting open-ended credit without written invoices or credit limits.",
                            ),
                            (
                                "1.2 4-Week Rolling Cashflow Forecast",
                                "Project upcoming cash inflows and fixed obligations (rent, staff, stock restock) 4 weeks "
                                "ahead to prevent liquidity crunches.",
                                "1. List confirmed opening cash + expected weekly sales inflows.\n"
                                "2. Subtract scheduled rent, salaries, loan repayments, and supplier orders.\n"
                                "3. Adjust stock purchases early if any week projects a cash deficit.\n"
                                "Trap: Confusing paper profit on credit sales with actual cash in the bank.",
                            ),
                        ],
                    ),
                    (
                        "Module 2: Monthly Profit & Loss (P&L) Statement & Freelance Bookkeeping Service",
                        [
                            (
                                "2.1 Preparing Monthly Income Statements (Revenue, COGS, Gross & Net Profit)",
                                "Compile monthly Revenue, Cost of Goods Sold (COGS), Operating Expenses, and Net Profit "
                                "into a clean bank- and tax-ready financial summary.",
                                "1. Total monthly Revenue and subtract COGS to find Gross Profit.\n"
                                "2. Subtract operating expenses (rent, power, transport, stipends, POS fees) to get Net Profit.\n"
                                "3. Reconcile closing ledger cash against actual bank statement + till cash.\n"
                                "Trap: Counting loan proceeds or owner capital injections as sales revenue.",
                            ),
                            (
                                "2.2 Launching a Self-Employed Bookkeeping & POS Audit Service for Local Shops",
                                "Package weekly cashbook setup, stock audits, and monthly P&L preparation as a recurring "
                                "retainer service for 5 to 15 local businesses in your community.",
                                "1. Deliver a 1-day POS & Cashbook cleanup diagnostic for a local shop.\n"
                                "2. Offer weekly reconciliation + monthly P&L reporting on a predictable retainer.\n"
                                "3. Maintain strict client data confidentiality and 3-2-1 backups.\n"
                                "Trap: Delivering spreadsheets without training the shopkeeper on daily entry habits.",
                            ),
                        ],
                    ),
                ],
                "quiz": [
                    (
                        "Why can a profitable business still run out of cash if it does not track Accounts Receivable?",
                        "Because revenue booked on unpaid credit sales is not yet spendable cash in the till or bank",
                        "Because Profit & Loss statements ignore rent and electricity",
                        "Because POS terminals automatically refund credit sales",
                        "Because FIFO increases bank interest",
                        "A",
                        "Profit includes credit sales, but bills and restocking require collected cash—making receivables tracking essential.",
                    ),
                    (
                        "Which formula correctly computes Net Operating Profit on a monthly Profit & Loss statement?",
                        "Gross Profit - Total Operating Expenses (Rent, Power, Transport, Stipends, POS Fees)",
                        "Total Cash Inflows + Owner Personal Drawings",
                        "Opening Stock + Closing Stock",
                        "Total Customer Debt + Supplier Debt",
                        "A",
                        "Net Operating Profit equals Gross Profit (Revenue minus COGS) minus all operating expenses.",
                    ),
                ],
            },
        ]

        lesson_media = {
            ("tier_1", "1.1"): ("vocational/diagrams/bookkeeping/t1_cashbook_pos.svg", "Figure 1.1: Daily Cashbook, POS Settlement & Float Reconciliation Workflow", ""),
            ("tier_1", "1.2"): ("vocational/diagrams/bookkeeping/t1_cashbook_pos.svg", "Figure 1.2: POS Terminal Approval & Real-Time Bank Transfer Verification", ""),
            ("tier_1", "2.1"): ("vocational/diagrams/bookkeeping/t1_cashbook_pos.svg", "Figure 2.1: End-of-Day Z-Report & Cash Variance Audit", ""),
            ("tier_1", "2.2"): ("vocational/diagrams/bookkeeping/t1_cashbook_pos.svg", "Figure 2.2: Formula-Driven Digital Cashbook Structure", ""),
            ("tier_2", "1.1"): ("vocational/diagrams/bookkeeping/t2_inventory_margin.svg", "Figure T2-1.1: Landed Unit Cost & Gross Margin Calculation", ""),
            ("tier_2", "1.2"): ("vocational/diagrams/bookkeeping/t2_inventory_margin.svg", "Figure T2-1.2: Technical Trade Quote & Overhead Recovery Breakdown", ""),
            ("tier_2", "2.1"): ("vocational/diagrams/bookkeeping/t2_inventory_margin.svg", "Figure T2-2.1: FIFO Stock Card & Automated Reorder Level", ""),
            ("tier_2", "2.2"): ("vocational/diagrams/bookkeeping/t2_inventory_margin.svg", "Figure T2-2.2: Weekly Physical Count & Shrinkage Reconciliation", ""),
            ("tier_3", "1.1"): ("vocational/diagrams/bookkeeping/t3_pl_tax_audit.svg", "Figure T3-1.1: Accounts Receivable Aging & Working Capital Control", ""),
            ("tier_3", "1.2"): ("vocational/diagrams/bookkeeping/t3_pl_tax_audit.svg", "Figure T3-1.2: 4-Week Rolling Cashflow Forecast", ""),
            ("tier_3", "2.1"): ("vocational/diagrams/bookkeeping/t3_pl_tax_audit.svg", "Figure T3-2.1: Monthly Profit & Loss (P&L) Statement Architecture", ""),
            ("tier_3", "2.2"): ("vocational/diagrams/bookkeeping/t3_pl_tax_audit.svg", "Figure T3-2.2: Self-Employed Bookkeeping Retainer Workflow", ""),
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
                            "summary": f"Applied bookkeeping and enterprise accounting module for {course.title}.",
                        },
                    ),
                )
                for l_order, (l_title, l_obj, l_steps) in enumerate(lessons, start=1):
                    code_prefix = l_title.split(" ", 1)[0]
                    v_path, v_cap, v_url = lesson_media.get(
                        (spec["tier"], code_prefix),
                        ("vocational/diagrams/bookkeeping/t1_cashbook_pos.svg", f"Visual Guide: {l_title}", ""),
                    )
                    TradeLesson.objects.update_or_create(
                        module=mod,
                        order=l_order,
                        defaults=_filter_fields(
                            TradeLesson,
                            {
                                "title": l_title,
                                "estimated_minutes": 35,
                                "learning_objectives": l_obj,
                                "practical_walkthrough": l_steps,
                                "practice_activity": l_steps,
                                "diagram_or_visual_guide": (
                                    f"[{v_cap}]\n"
                                    f"Review the visual workflow below and practice reconciling sample figures in the interactive Cashbook & Margin Lab."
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
                        "time_limit_minutes": 20,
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
                "Z-Report & Daily Reconciliation",
                "End-of-day POS batch settlement and cashbook check verifying that physical till cash plus settled bank/POS inflows match expected totals.",
                {
                    "fr": ("Rapport Z et rapprochement quotidien", "Clôture POS de fin de journée vérifiant que les espèces et virements correspondent au livre de caisse."),
                    "es": ("Informe Z y conciliación diaria", "Cierre diario del POS que verifica que el efectivo y transferencias coincidan con el libro de caja."),
                    "de": ("Z-Bericht & Tagesabschluss", "Täglicher Kassen- und POS-Abgleich zwischen Soll- und Ist-Bestand."),
                    "ha": ("Rahoton Z da Daidaita Lissafin Rana", "Duba kuɗin hannu da na POS a ƙarshen rana don tabbatar da daidaito da littafin lissafi."),
                    "ig": ("Akụkọ Z na Ndozi Ego Kwa Ụbọchị", "Nyocha ego dị n'aka na POS na njedebe ụbọchị iji hụ na ha dabara n'akwụkwọ ego."),
                    "yo": ("Ìròyìn Z àti Ìṣàtúnṣe Owó Ojoojúmọ́", "Àyẹ̀wò owó ọwọ́ àti POS ní ìparí ọjọ́ láti rí i pé ó bá ìwé ìṣirò mu."),
                },
            ),
            (
                "Landed Unit Cost",
                "The true total cost of acquiring one sellable unit, including wholesale purchase price, transport/freight, packaging, and handling.",
                {
                    "fr": ("Coût unitaire rendu", "Coût total réel d'une unité vendable incluant prix d'achat, transport et emballage."),
                    "es": ("Costo unitario puesto en tienda", "Costo total real de una unidad vendible incluyendo compra, transporte y empaque."),
                    "de": ("Einstandspreis pro Stück", "Gesamtkosten pro verkaufsfähiger Einheit inklusive Einkauf, Transport und Verpackung."),
                    "ha": ("Haƙiƙanin Farashin Kaya (Landed Cost)", "Jimillar kuɗin sayen kaya haɗe da kuɗin mota, marufi, da sauke kaya."),
                    "ig": ("Ọnụ Ahịa Zuru Ezu (Landed Cost)", "Mkpokọta ego e ji zụta otu ngwaahịa gụnyere ụgbọ njem na nkwakọ ngwaahịa."),
                    "yo": ("Iye Owó Ọjà Lápapọ̀ (Landed Cost)", "Àpapọ̀ iye tí a fi ra ẹyọ ọjà kan pẹ̀lú owó ọkọ̀ àti ìdìpọ̀."),
                },
            ),
            (
                "Gross Margin vs. Markup",
                "Gross Margin is profit divided by selling price; Markup is profit divided by unit cost. Confusing them causes systematic underpricing.",
                {
                    "fr": ("Marge brute vs Taux de marque", "La marge brute rapporte le profit au prix de vente ; le markup le rapporte au coût d'achat."),
                    "es": ("Margen bruto vs Recargo", "El margen bruto divide la ganancia entre el precio de venta; el recargo la divide entre el costo."),
                    "de": ("Bruttomarge vs. Aufschlag", "Bruttomarge bezieht Gewinn auf den Verkaufspreis; Aufschlag auf den Einkaufspreis."),
                    "ha": ("Ribar Kasuwanci (Gross Margin vs Markup)", "Gross Margin yana auna riba bisa farashin sayarwa, yayin da Markup ke auna riba bisa farashin saye."),
                    "ig": ("Uru Ahịa (Gross Margin vs Markup)", "Gross Margin na-atụ uru dabere n'ọnụ ahịa ire ere; Markup dabere n'ọnụ ahịa izụta."),
                    "yo": ("Èrè Ọjà (Gross Margin vs Markup)", "Gross Margin ń wọn èrè láti ara iye títà; Markup ń wọn èrè láti ara iye rírà."),
                },
            ),
            (
                "FIFO (First-In, First-Out)",
                "Inventory management rule ensuring the oldest stock batch is sold first to prevent expiration, spoilage, or obsolete inventory loss.",
                {
                    "fr": ("FIFO (Premier entré, premier sorti)", "Règle de gestion des stocks vendant les lots les plus anciens en premier."),
                    "es": ("FIFO (Primero en entrar, primero en salir)", "Regla de inventario que vende primero los lotes más antiguos para evitar pérdidas."),
                    "de": ("FIFO-Prinzip", "Lagerprinzip, bei dem zuerst eingelagerte Ware auch zuerst verkauft wird."),
                    "ha": ("Tsarin FIFO (Farkon Shiga, Farkon Fita)", "Dokar sayar da tsofaffin kaya tukuna kafin sababbi don guje wa lalacewa."),
                    "ig": ("Usoro FIFO (Nke Mbụ Batara, Nke Mbụ Pụta)", "Iwu na-eme ka e ree ngwaahịa ochie mbụ tupu nke ọhụrụ iji gbochie mmebi."),
                    "yo": ("Ìlànà FIFO (Àkọ́wọlé, Àkọ́jáde)", "Òfin títà àwọn ọjà àtijọ́ ní àkọ́kọ́ kí wọ́n má baà bàjẹ́."),
                },
            ),
            (
                "Profit & Loss Statement (P&L)",
                "Monthly financial report summarizing Revenue, Cost of Goods Sold (COGS), Operating Expenses, and Net Operating Profit.",
                {
                    "fr": ("Compte de résultat (P&L)", "Rapport mensuel résumant chiffre d'affaires, coût des ventes, charges et bénéfice net."),
                    "es": ("Estado de pérdidas y ganancias (P&L)", "Informe mensual de ingresos, costo de ventas, gastos operativos y utilidad neta."),
                    "de": ("Gewinn- und Verlustrechnung (GuV)", "Monatsbericht über Umsatzerlöse, Wareneinsatz, Betriebskosten und Reingewinn."),
                    "ha": ("Rahoton Riba da Asara (P&L)", "Lissafin wata-wata da ke nuna jimillar ciniki, kuɗin kaya, kashe-kashe, da tsantsar riba."),
                    "ig": ("Nkwupụta Uru na Mfu (P&L)", "Akụkọ kwa ọnwa na-egosi ego a kpatara, ọnụ ahịa ngwaahịa, mmefu, na uru fọdụrụ."),
                    "yo": ("Àkọsílẹ̀ Èrè àti Àdánù (P&L)", "Ìròyìn oṣooṣù tí ń fi owó tí ó wọlé, iye ọjà, ìnáwó, àti èrè gidi hàn."),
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
                        "glossary_category": "general",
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
                "category": "Enterprise, Commerce & Digital Finance",
                "sub_category": "Digital Bookkeeping & POS Operations",
                "title": "Digital Bookkeeping, POS Operations & Micro-Enterprise Accounting (Tiers 1–3)",
                "tier_scope": "Tier 1 Cashbook & POS • Tier 2 Stock & Margins • Tier 3 P&L & Audit QR",
                "summary": (
                    "Self-employment financial literacy and freelance bookkeeping pathway equipping shop owners, "
                    "POS agents, and vocational graduates to eliminate cash leakage, price goods profitably, "
                    "track FIFO inventory, and produce bank-ready monthly Profit & Loss statements."
                ),
                "target_audience": (
                    "Micro-enterprise owners, POS/mobile money agents, vocational trade graduates, market traders, "
                    "cooperative treasurers, and aspiring freelance bookkeepers."
                ),
                "is_low_data_friendly": True,
                "startup_tool_cost": "low",
                "development_status": "pilot_ready",
                "linked_trade_course": tier1_course,
                "display_order": 6,
                "sponsorship_cta_label": "Sponsor 100-Enterprise Bookkeeping & POS Cohort ($5,800)",
            },
        )
        roadmap_obj, _ = RoadmapCourse.objects.update_or_create(
            slug="digital-bookkeeping-pos-micro-enterprise-accounting",
            defaults=roadmap_defaults,
        )

        slots = [
            (
                "Enterprise Bookkeeping Workstation & Thermal Receipt Printer Kit (10 Sets)",
                "hardware",
                "14-inch business laptops preloaded with LibreOffice Calc cashbook/P&L templates plus 58mm USB/Bluetooth thermal receipt printers.",
                "low",
                "$4,100 (₦6,560,000)",
                1,
            ),
            (
                "POS Float, Cashbox & Laminated Ledger Control Pack (25 Shop Kits)",
                "tool",
                "Lockable steel cashboxes, numbered duplicate voucher books, waterproof POS slip organizers, and laminated margin/Z-report cards.",
                "low",
                "$650 (₦1,040,000)",
                2,
            ),
            (
                "100-Entrepreneur Tier 2 & Tier 3 Accounting & QR Audit Voucher Cohort",
                "software",
                "Covers Tier 2 inventory/margin practicals, Tier 3 P&L assessments, and QR-verifiable enterprise bookkeeping certificates.",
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
                "SUCCESS: Seeded Tier 1-3 Digital Bookkeeping, POS Operations & Micro-Enterprise Accounting track (3 tiers, 6 modules, 12 lessons, 7-language glossary, and RoadmapCourse)."
            )
        )
