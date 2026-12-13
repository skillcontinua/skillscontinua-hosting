import hashlib
import hmac
import json
import os
import urllib.request
import uuid
from io import BytesIO

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import translation as dj_translation
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import (
    ArticulationCertificate,
    ArticulationCourse,
    ArticulationEnrollment,
    ArticulationLesson,
    ArticulationLessonProgress,
    ArticulationPricingPlan,
)


def _get_paystack_secret():
    return (getattr(settings, "PAYSTACK_SECRET_KEY", "") or os.environ.get("PAYSTACK_SECRET_KEY", "")).strip()


def _get_stripe_secret():
    return (getattr(settings, "STRIPE_SECRET_KEY", "") or os.environ.get("STRIPE_SECRET_KEY", "")).strip()


PRICING_UI_TRANSLATIONS = {
    "en": {
        "badge": "Invest in Measurable Communication Power",
        "heading": "Choose Your Articulation Mastery Path",
        "sub": "Start free on Card 1 (Lessons 1–9), preview Lesson 1 of every advanced module, and unlock full career-ready training + verifiable PDF/QR certification.",
        "popular": "Most Popular • Save 45%",
        "free_badge": "Free Forever",
        "single_badge": "Single Card Unlock",
        "free_sub": "Instant free enrollment",
        "one_time": "USD one-time unlock",
        "cta_free": "Activate Free Tier",
        "cta_paystack": "Unlock Now (Local & International Cards / Bank)",
        "cta_stripe": "Pay with Card / Stripe (USD)",
        "plans": {
            "articulation-starter-foundation": {
                "name": "Tier 1 — Foundation Clarity (Card 1)",
                "tagline": "Build daily vocal confidence, breath support, and consonant clarity at zero cost.",
                "bullets": [
                    "Full access to Card 1 (Lessons 1–9 across Modules 1–3)",
                    "Native MP3 audio narration in all 7 languages",
                    "Free preview access to Lesson 1 of every advanced module (18 free lessons total)",
                    "Downloadable Foundation study notes",
                ],
            },
            "articulation-connected-fluency-pass": {
                "name": "Tier 2 — Digital & Everyday Fluency (Card 2)",
                "tagline": "Command phone calls, voice notes, online meetings, and recorded micro-tutorials.",
                "bullets": [
                    "Unlocks all 9 lessons in Card 2 (Lessons 10–18)",
                    "Phone & low-bandwidth phonetic spelling protocols",
                    "Virtual meeting turn-taking & remote handoff scripts",
                    "Verifiable Tier 2 Digital Fluency PDF Certificate",
                ],
            },
            "articulation-workplace-authority-pass": {
                "name": "Tier 3 — Workplace & Negotiation Authority (Card 3)",
                "tagline": "Win interviews, lead technical briefings, calm upset clients, and state prices without apology.",
                "bullets": [
                    "Unlocks all 9 lessons in Card 3 (Lessons 19–27)",
                    "SBAR safety-critical handover & 15-minute standup templates",
                    "Customer de-escalation & value-first pricing frameworks",
                    "Verifiable Tier 3 Workplace Authority PDF Certificate",
                ],
            },
            "articulation-all-access-mastery": {
                "name": "Complete 36-Lesson Mastery Pass (All 4 Cards + PDF/QR Credential)",
                "tagline": "Lifetime access to all 36 lessons across Cards 1–4 plus your verified Executive PDF Certificate.",
                "bullets": [
                    "Unlocks ALL 36 lessons across Cards 1, 2, 3 & 4 (Save 45% vs individual tiers)",
                    "Includes Card 4 Executive Presence, Impromptu PREP, Media Bridging & Keynotes (Lessons 28–36)",
                    "Full multilingual MP3 audio streaming across all 7 languages",
                    "Official Verifiable PDF Certificate of Articulation Mastery in your language",
                ],
            },
        },
    },
    "sw": {
        "badge": "Wekeza Katika Nguvu ya Mawasiliano Yanayopimika",
        "heading": "Chagua Njia Yako ya Umahiri wa Matamshi",
        "sub": "Anza bure kwenye Kadi ya 1 (Masomo 1–9), hakiki Somo la 1 la kila moduli ya juu, na ufungue mafunzo kamili + cheti cha PDF kinachothibitishwa.",
        "popular": "Maarufu Zaidi • Okoa 45%",
        "free_badge": "Bure Milele",
        "single_badge": "Fungua Kadi Moja",
        "free_sub": "Usajili wa bure wa papo hapo",
        "one_time": "USD malipo ya mara moja",
        "cta_free": "Washa Kiwango cha Bure",
        "cta_paystack": "Fungua Sasa (Kadi za Ndani na Kimataifa / Benki)",
        "cta_stripe": "Lipa kwa Kadi / Stripe (USD)",
        "plans": {
            "articulation-starter-foundation": {
                "name": "Ngazi ya 1 — Msingi wa Uwazi (Kadi ya 1)",
                "tagline": "Jenga kujiamini kwa sauti, udhibiti wa pumzi, na matamshi sahihi bila malipo.",
                "bullets": [
                    "Ufikiaji kamili wa Kadi ya 1 (Masomo 1–9 katika Moduli 1–3)",
                    "Usomaji wa sauti ya MP3 katika lugha zote 7",
                    "Hakikisho la bure la Somo la 1 la kila moduli ya juu (masomo 18 bure)",
                    "Muhtasari wa masomo ya msingi unaoweza kupakuliwa",
                ],
            },
            "articulation-connected-fluency-pass": {
                "name": "Ngazi ya 2 — Ufasaha wa Simu na Dijitali (Kadi ya 2)",
                "tagline": "Simamia simu, ujumbe wa sauti, mikutano ya mtandaoni, na mafunzo yaliyorekodiwa.",
                "bullets": [
                    "Hufungua masomo yote 9 katika Kadi ya 2 (Masomo 10–18)",
                    "Mbinu za kutamka nambari na majina kwenye simu zenye mtandao hafifu",
                    "Miundo ya kuongoza mikutano ya mtandaoni",
                    "Cheti cha PDF kinachothibitishwa cha Ngazi ya 2",
                ],
            },
            "articulation-workplace-authority-pass": {
                "name": "Ngazi ya 3 — Mamlaka Kazini na Majadiliano (Kadi ya 3)",
                "tagline": "Shinda usaili wa kazi, ongoza taarifa za kiufundi, tuliza wateja, na taja bei kwa kujiamini.",
                "bullets": [
                    "Hufungua masomo yote 9 katika Kadi ya 3 (Masomo 19–27)",
                    "Violezo vya makabidhiano ya zamu (SBAR) na mikutano mifupi",
                    "Mbinu za kutuliza malalamiko ya wateja na kutaja bei bila kuomba msamaha",
                    "Cheti cha PDF kinachothibitishwa cha Ngazi ya 3",
                ],
            },
            "articulation-all-access-mastery": {
                "name": "Pasi Kamili ya Masomo 36 (Kadi Zote 4 + Cheti cha PDF/QR)",
                "tagline": "Ufikiaji wa kudumu wa masomo yote 36 katika Kadi 1–4 pamoja na Cheti chako rasmi cha PDF.",
                "bullets": [
                    "Hufungua MASOMO YOTE 36 katika Kadi 1, 2, 3 & 4 (Okoa 45%)",
                    "Inajumuisha Kadi ya 4: Hotuba Kuu, Majibu ya Papo Hapo (PREP), na Uongozi (Masomo 28–36)",
                    "Sauti kamili ya MP3 katika lugha zote 7",
                    "Cheti Rasmi cha PDF kinachothibitishwa katika lugha yako",
                ],
            },
        },
    },
    "ig": {
        "badge": "Tinye Ego n'Ike Nkwukọrịta Doro Anya",
        "heading": "Họrọ Ụzọ Ọkachamara Nkwupụta Okwu Gị",
        "sub": "Malite n'efu na Kaadị 1 (Nkuzi 1–9), lee Nkuzi 1 nke modul ọ bụla n'efu, ma meghee nkuzi niile + Asambodo PDF a na-enyocha.",
        "popular": "Nke A Kachasị Ahọrọ • Chekwaa 45%",
        "free_badge": "N'efu Mgbe Niile",
        "single_badge": "Meghee Otu Kaadị",
        "free_sub": "Ndebanye aha n'efu ozugbo",
        "one_time": "USD ịkwụ ụgwọ otu ugboro",
        "cta_free": "Malite Ọkwa N'efu",
        "cta_paystack": "Meghee Ugbu a (Kaadị Obodo na Mba Ọzọ / Ụlọ Akụ)",
        "cta_stripe": "Kwụọ ụgwọ na Kaadị / Stripe (USD)",
        "plans": {
            "articulation-starter-foundation": {
                "name": "Ọkwa 1 — Ntọala Nkwupụta Doro Anya (Kaadị 1)",
                "tagline": "Wulite obi ike olu kwa ụbọchị, nkwado iku ume, na nkwupụta mgbochiume n'efu.",
                "bullets": [
                    "Nnwere onwe zuru oke na Kaadị 1 (Nkuzi 1–9 n'ime Modul 1–3)",
                    "Ọdịyo MP3 n'asụsụ 7 niile",
                    "Nlele n'efu nke Nkuzi 1 na modul ọ bụla dị elu (nkuzi 18 n'efu)",
                    "Ndetu ọmụmụ ntọala a na-ebudata",
                ],
            },
            "articulation-connected-fluency-pass": {
                "name": "Ọkwa 2 — Nkwukọrịta Ekwentị na Dijitalụ (Kaadị 2)",
                "tagline": "Chịkwaa oku ekwentị, ozi olu, nzukọ ịntanetị, na nkuzi ndị e dekọrọ.",
                "bullets": [
                    "Na-emeghe nkuzi 9 niile dị na Kaadị 2 (Nkuzi 10–18)",
                    "Usoro mkpọpụta mkpụrụokwu na nọmba n'ekwentị",
                    "Atụmatụ nzukọ ịntanetị na nnyefe ọrụ",
                    "Asambodo PDF Ọkwa 2 a na-enyocha",
                ],
            },
            "articulation-workplace-authority-pass": {
                "name": "Ọkwa 3 — Ikike Ọrụ na Azụmahịa (Kaadị 3)",
                "tagline": "Merie ajụjụ ọnụ ọrụ, duo nkọwa teknụzụ, mee ka ndị ahịa jụrụ oyi, ma kwuo ọnụahịa n'atụghị egwu.",
                "bullets": [
                    "Na-emeghe nkuzi 9 niile dị na Kaadị 3 (Nkuzi 19–27)",
                    "Usoro nnyefe ọrụ SBAR na nzukọ nkeji 15",
                    "Usoro idozi mkpesa ndị ahịa na ikwu ọnụahịa",
                    "Asambodo PDF Ọkwa 3 a na-enyocha",
                ],
            },
            "articulation-all-access-mastery": {
                "name": "Pasi Zuru Oke nke Nkuzi 36 (Kaadị 4 Niile + Asambodo PDF/QR)",
                "tagline": "Nnwere onwe ebighị ebi na nkuzi 36 niile n'ime Kaadị 1–4 gbakwunyere Asambodo PDF gị.",
                "bullets": [
                    "Na-emeghe NKUZI 36 NIILE n'ime Kaadị 1, 2, 3 & 4 (Chekwaa 45%)",
                    "Gụnyere Kaadị 4: Okwu Isi N'ihu Ọha, Ọsịsa Ngwa Ngwa (PREP), na Nduzi (Nkuzi 28–36)",
                    "Ọdịyo MP3 zuru oke n'asụsụ 7 niile",
                    "Asambodo PDF Nkwupụta Okwu Ọkachamara n'asụsụ gị",
                ],
            },
        },
    },
    "fr": {
        "badge": "Investissez dans une Communication Mesurable",
        "heading": "Choisissez Votre Parcours de Maîtrise",
        "sub": "Commencez gratuitement sur la Carte 1 (Leçons 1–9), prévisualisez la Leçon 1 de chaque module avancé et débloquez les 36 leçons + certificat PDF vérifiable.",
        "popular": "Le Plus Populaire • Économisez 45 %",
        "free_badge": "Gratuit à Vie",
        "single_badge": "Déblocage Carte Unique",
        "free_sub": "Inscription gratuite immédiate",
        "one_time": "USD paiement unique",
        "cta_free": "Activer le Niveau Gratuit",
        "cta_paystack": "Débloquer (Cartes Locales & Internationales / Banque)",
        "cta_stripe": "Payer par Carte / Stripe (USD)",
        "plans": {},
    },
    "es": {
        "badge": "Invierte en Comunicación Clara y Medible",
        "heading": "Elige Tu Ruta de Dominio en Articulación",
        "sub": "Comienza gratis en la Tarjeta 1 (Lecciones 1–9), previsualiza la Lección 1 de cada módulo avanzado y desbloquea las 36 lecciones + certificado PDF verificable.",
        "popular": "Más Popular • Ahorra 45 %",
        "free_badge": "Gratis para Siempre",
        "single_badge": "Desbloqueo de Tarjeta",
        "free_sub": "Inscripción gratuita inmediata",
        "one_time": "USD pago único",
        "cta_free": "Activar Nivel Gratuito",
        "cta_paystack": "Desbloquear (Tarjetas Locales e Internacionales / Banco)",
        "cta_stripe": "Pagar con Tarjeta / Stripe (USD)",
        "plans": {},
    },
    "pt": {
        "badge": "Invista em Comunicação Clara e Mensurável",
        "heading": "Escolha Sua Trilha de Maestria em Articulação",
        "sub": "Comece grátis no Cartão 1 (Lições 1–9), visualize a Lição 1 de cada módulo avançado e desbloqueie todas as 36 lições + certificado PDF verificável.",
        "popular": "Mais Popular • Economize 45%",
        "free_badge": "Grátis para Sempre",
        "single_badge": "Desbloqueio de Cartão",
        "free_sub": "Inscrição gratuita imediata",
        "one_time": "USD pagamento único",
        "cta_free": "Ativar Nível Gratuito",
        "cta_paystack": "Desbloquear (Cartões Locais e Internacionais / Banco)",
        "cta_stripe": "Pagar com Cartão / Stripe (USD)",
        "plans": {},
    },
    "ar": {
        "badge": "استثمر في قوة التواصل الواضح",
        "heading": "اختر مسار إتقان النطق والخطابة",
        "sub": "ابدأ مجاناً في البطاقة 1 (الدروس 1–9)، وعاين الدرس الأول من كل وحدة متقدمة، وافتح جميع الدروس الـ 36 + شهادة PDF موثقة.",
        "popular": "الأكثر طلباً • وفر 45%",
        "free_badge": "مجاني للأبد",
        "single_badge": "فتح بطاقة واحدة",
        "free_sub": "تسجيل مجاني فوري",
        "one_time": "دولار أمريكي دفعة واحدة",
        "cta_free": "تفعيل المستوى المجاني",
        "cta_paystack": "افتح الآن (البطاقات المحلية والدولية / التحويل البنكي)",
        "cta_stripe": "الدفع بالبطاقة / Stripe (USD)",
        "plans": {},
    },
}


def user_unlocked_course_ids(user):
    if not user or not user.is_authenticated:
        return set()
    if user.is_staff or user.is_superuser:
        return "ALL"
    active = ArticulationEnrollment.objects.filter(user=user, status="active").select_related("plan")
    unlocked = set()
    for enr in active:
        if enr.plan.scope == "all_access":
            return "ALL"
        if enr.course_id:
            unlocked.add(enr.course_id)
        elif enr.plan.course_id:
            unlocked.add(enr.plan.course_id)
    return unlocked


def home(request):
    courses = list(ArticulationCourse.objects.prefetch_related("modules__lessons").order_by("id"))
    featured_course = next((c for c in courses if c.is_featured), None) or (courses[0] if courses else None)
    unlocked_ids = user_unlocked_course_ids(request.user)
    plans = ArticulationPricingPlan.objects.filter(is_active=True)

    completed_ids = set()
    certificates = []
    if request.user.is_authenticated:
        completed_ids = set(
            ArticulationLessonProgress.objects.filter(user=request.user, completed=True).values_list("lesson_id", flat=True)
        )
        certificates = list(ArticulationCertificate.objects.filter(user=request.user))

    for idx, c in enumerate(courses, start=1):
        c.card_number = idx
        c.has_full_access = (
            c.is_free_tier
            or unlocked_ids == "ALL"
            or (isinstance(unlocked_ids, set) and c.id in unlocked_ids)
        )
        c_lessons = [l for m in c.modules.all() for l in m.lessons.all()]
        c.total_lessons_count = len(c_lessons)
        c.completed_lessons_count = sum(1 for l in c_lessons if l.id in completed_ids)

    return render(
        request,
        "articulation/home.html",
        {
            "courses": courses,
            "featured_course": featured_course,
            "plans": plans,
            "completed_count": len(completed_ids),
            "certificates": certificates,
        },
    )


def course_detail(request, slug):
    course = get_object_or_404(
        ArticulationCourse.objects.prefetch_related("modules__lessons"),
        slug=slug,
    )
    unlocked_ids = user_unlocked_course_ids(request.user)
    has_course_access = (
        course.is_free_tier
        or unlocked_ids == "ALL"
        or (isinstance(unlocked_ids, set) and course.id in unlocked_ids)
    )
    completed_ids = set()
    certificate = None
    if request.user.is_authenticated:
        completed_ids = set(
            ArticulationLessonProgress.objects.filter(
                user=request.user, lesson__module__course=course, completed=True
            ).values_list("lesson_id", flat=True)
        )
        certificate = ArticulationCertificate.objects.filter(user=request.user, course=course).first()

    matching_plan = (
        ArticulationPricingPlan.objects.filter(is_active=True, course=course).first()
        or ArticulationPricingPlan.objects.filter(is_active=True, scope="all_access").first()
    )
    all_access_plan = ArticulationPricingPlan.objects.filter(is_active=True, scope="all_access").first()

    return render(
        request,
        "articulation/course_detail.html",
        {
            "course": course,
            "modules": course.modules.all(),
            "has_course_access": has_course_access,
            "completed_ids": completed_ids,
            "certificate": certificate,
            "matching_plan": matching_plan,
            "all_access_plan": all_access_plan,
        },
    )


def lesson_detail(request, slug, lesson_id):
    course = get_object_or_404(ArticulationCourse, slug=slug)
    lesson = get_object_or_404(
        ArticulationLesson.objects.select_related("module__course"),
        pk=lesson_id,
        module__course=course,
    )
    all_lessons = list(
        ArticulationLesson.objects.filter(module__course=course).order_by(
            "module__order", "order", "id"
        )
    )
    idx = all_lessons.index(lesson)
    prev_lesson = all_lessons[idx - 1] if idx > 0 else None
    next_lesson = all_lessons[idx + 1] if idx < len(all_lessons) - 1 else None

    unlocked_ids = user_unlocked_course_ids(request.user)
    has_course_access = (
        course.is_free_tier
        or unlocked_ids == "ALL"
        or (isinstance(unlocked_ids, set) and course.id in unlocked_ids)
    )
    is_unlocked = lesson.is_free_preview or has_course_access

    is_completed = False
    if request.user.is_authenticated:
        is_completed = ArticulationLessonProgress.objects.filter(
            user=request.user, lesson=lesson, completed=True
        ).exists()

    matching_plan = (
        ArticulationPricingPlan.objects.filter(is_active=True, course=course).first()
        or ArticulationPricingPlan.objects.filter(is_active=True, scope="all_access").first()
    )
    all_access_plan = ArticulationPricingPlan.objects.filter(is_active=True, scope="all_access").first()

    return render(
        request,
        "articulation/lesson_detail.html",
        {
            "course": course,
            "lesson": lesson,
            "prev_lesson": prev_lesson,
            "next_lesson": next_lesson,
            "is_unlocked": is_unlocked,
            "has_course_access": has_course_access,
            "is_completed": is_completed,
            "matching_plan": matching_plan,
            "all_access_plan": all_access_plan,
        },
    )


def pricing(request):
    lang = (dj_translation.get_language() or "en").split("-")[0].lower()
    ui = PRICING_UI_TRANSLATIONS.get(lang) or PRICING_UI_TRANSLATIONS["en"]
    en_plans_map = PRICING_UI_TRANSLATIONS["en"]["plans"]
    lang_plans_map = ui.get("plans") or {}

    plans = list(ArticulationPricingPlan.objects.filter(is_active=True).select_related("course"))
    for p in plans:
        p_loc = lang_plans_map.get(p.slug) or en_plans_map.get(p.slug) or {}
        p.display_name = p_loc.get("name") or p.name
        p.display_tagline = p_loc.get("tagline") or p.tagline
        p.display_bullets = p_loc.get("bullets") or p.bullet_list

    unlocked_ids = user_unlocked_course_ids(request.user)
    return render(
        request,
        "articulation/pricing.html",
        {
            "plans": plans,
            "unlocked_ids": unlocked_ids,
            "ui": ui,
        },
    )


@login_required
def checkout_plan(request, plan_slug):
    plan = get_object_or_404(ArticulationPricingPlan, slug=plan_slug, is_active=True)

    if plan.price_ngn == 0 and float(plan.price_usd) == 0:
        ref = f"FREE-{request.user.id}-{plan.slug}-{uuid.uuid4().hex[:6].upper()}"
        enr = ArticulationEnrollment.objects.create(
            user=request.user,
            plan=plan,
            course=plan.course,
            gateway="free",
            currency="NGN",
            amount_paid=0,
            reference=ref,
        )
        enr.activate()
        messages.success(request, f"Activated: {plan.name}")
        if plan.course:
            return redirect("articulation:course_detail", slug=plan.course.slug)
        return redirect("articulation:home")

    gateway = (request.POST.get("gateway") or request.GET.get("gateway") or "paystack").lower()
    reference = f"SC-ART-{request.user.id}-{uuid.uuid4().hex[:10].upper()}"
    callback_url = request.build_absolute_uri(reverse("articulation:payment_verify")) + f"?reference={reference}"

    if gateway == "stripe":
        stripe_secret = _get_stripe_secret()
        ArticulationEnrollment.objects.create(
            user=request.user,
            plan=plan,
            course=plan.course,
            gateway="stripe",
            currency="USD",
            amount_paid=plan.price_usd,
            reference=reference,
        )
        if not stripe_secret:
            messages.info(
                request,
                "Stripe checkout key (STRIPE_SECRET_KEY) is not configured on this server yet. "
                "Use Paystack (NGN) or add STRIPE_SECRET_KEY in Render Environment Variables.",
            )
            return redirect("articulation:pricing")

        try:
            import stripe
            stripe.api_key = stripe_secret
            session = stripe.checkout.Session.create(
                mode="payment",
                customer_email=request.user.email or None,
                line_items=[
                    {
                        "price_data": {
                            "currency": "usd",
                            "unit_amount": int(float(plan.price_usd) * 100),
                            "product_data": {
                                "name": plan.name,
                                "description": plan.tagline,
                            },
                        },
                        "quantity": 1,
                    }
                ],
                metadata={"reference": reference, "user_id": str(request.user.id), "plan_slug": plan.slug},
                success_url=callback_url + "&session_id={CHECKOUT_SESSION_ID}",
                cancel_url=request.build_absolute_uri(reverse("articulation:pricing")),
            )
            return redirect(session.url)
        except Exception as exc:
            messages.error(request, f"Stripe initialization error: {exc}")
            return redirect("articulation:pricing")

    paystack_secret = _get_paystack_secret()
    ArticulationEnrollment.objects.create(
        user=request.user,
        plan=plan,
        course=plan.course,
        gateway="paystack",
        currency="NGN",
        amount_paid=plan.price_ngn,
        reference=reference,
    )
    if not paystack_secret:
        messages.info(
            request,
            "Paystack secret key (PAYSTACK_SECRET_KEY) is not configured in Render Environment Variables yet.",
        )
        return redirect("articulation:pricing")

    try:
        payload = json.dumps(
            {
                "email": request.user.email or f"{request.user.username}@skillscontinua.com",
                "amount": int(plan.price_ngn) * 100,
                "reference": reference,
                "callback_url": callback_url,
                "metadata": {"user_id": request.user.id, "plan_slug": plan.slug},
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            "https://api.paystack.co/transaction/initialize",
            data=payload,
            headers={
                "Authorization": f"Bearer {paystack_secret}",
                "Content-Type": "application/json",
                "User-Agent": "Skillscontinua/1.0 (+https://skillscontinua-hosting-1.onrender.com)",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if data.get("status") and data.get("data", {}).get("authorization_url"):
            return redirect(data["data"]["authorization_url"])
        messages.error(request, "Unable to start Paystack checkout. Please try again.")
    except Exception as exc:
        messages.error(request, f"Paystack connection error: {exc}")
    return redirect("articulation:pricing")


def payment_verify(request):
    reference = (request.GET.get("reference") or request.GET.get("trxref") or "").strip()
    if not reference:
        return redirect("articulation:pricing")
    enr = get_object_or_404(ArticulationEnrollment, reference=reference)

    if enr.status == "active":
        messages.success(request, f"Access active: {enr.plan.name}")
        return redirect("articulation:home")

    if enr.gateway == "paystack":
        secret = _get_paystack_secret()
        if secret:
            req = urllib.request.Request(
                f"https://api.paystack.co/transaction/verify/{reference}",
                headers={
                    "Authorization": f"Bearer {secret}",
                    "User-Agent": "Skillscontinua/1.0 (+https://skillscontinua-hosting-1.onrender.com)",
                },
            )
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if data.get("status") and data.get("data", {}).get("status") == "success":
                enr.activate()
                messages.success(request, f"Payment confirmed! {enr.plan.name} is now unlocked.")
                return redirect("articulation:home")

    elif enr.gateway == "stripe":
        secret = _get_stripe_secret()
        session_id = request.GET.get("session_id", "").strip()
        if secret and session_id:
            import stripe
            stripe.api_key = secret
            session = stripe.checkout.Session.retrieve(session_id)
            if session.payment_status == "paid":
                enr.activate()
                messages.success(request, f"Payment confirmed! {enr.plan.name} is now unlocked.")
                return redirect("articulation:home")

    messages.warning(request, "Payment verification is still pending. Refresh shortly or contact support.")
    return redirect("articulation:pricing")


@csrf_exempt
@require_POST
def paystack_webhook(request):
    secret = _get_paystack_secret()
    sig = request.headers.get("x-paystack-signature", "")
    if secret:
        expected = hmac.new(secret.encode("utf-8"), request.body, hashlib.sha512).hexdigest()
        if not hmac.compare_digest(expected, sig):
            return HttpResponse(status=401)
    try:
        event = json.loads(request.body.decode("utf-8"))
        if event.get("event") == "charge.success":
            ref = event.get("data", {}).get("reference", "")
            enr = ArticulationEnrollment.objects.filter(reference=ref).first()
            if enr:
                enr.activate()
            else:
                from core.models import FrameworkEnrollment
                from core.academy_views import fulfill_framework_enrollment
                fw_enr = FrameworkEnrollment.objects.filter(reference=ref).first()
                if fw_enr:
                    meta_payload = event.get("data", {}).get("metadata") or {}
                    fulfill_framework_enrollment(fw_enr, plan_slug=meta_payload.get("plan_slug", ""))
    except Exception:
        pass
    return HttpResponse(status=200)


@login_required
@require_POST
def mark_lesson_complete(request, slug, lesson_id):
    course = get_object_or_404(ArticulationCourse, slug=slug)
    lesson = get_object_or_404(ArticulationLesson, pk=lesson_id, module__course=course)
    rating = max(1, min(5, int(request.POST.get("self_rating", 5) or 5)))

    ArticulationLessonProgress.objects.update_or_create(
        user=request.user,
        lesson=lesson,
        defaults={"completed": True, "self_rating": rating},
    )

    course_lessons = ArticulationLesson.objects.filter(module__course=course)
    completed_course_lessons = ArticulationLessonProgress.objects.filter(
        user=request.user, lesson__in=course_lessons, completed=True
    ).count()

    unlocked_ids = user_unlocked_course_ids(request.user)
    has_access = (
        course.is_free_tier
        or unlocked_ids == "ALL"
        or (isinstance(unlocked_ids, set) and course.id in unlocked_ids)
    )

    if has_access and completed_course_lessons >= course_lessons.count() and course_lessons.count() > 0:
        cert, created = ArticulationCertificate.objects.get_or_create(
            user=request.user,
            course=course,
            defaults={"credential_title": course.credential_awarded or f"{course.title} — Mastery Credential"},
        )
        if created:
            messages.success(
                request,
                f"Congratulations! You completed {course.title} and earned verified credential {cert.certificate_code}!",
            )

    total_lessons = ArticulationLesson.objects.count()
    total_completed = ArticulationLessonProgress.objects.filter(user=request.user, completed=True).count()
    if unlocked_ids == "ALL" and total_lessons > 0 and total_completed >= total_lessons:
        ArticulationCertificate.objects.get_or_create(
            user=request.user,
            course=None,
            defaults={"credential_title": "Skillscontinua Master Credential in Articulation & Executive Communication (36 Lessons)"},
        )

    return redirect("articulation:lesson_detail", slug=course.slug, lesson_id=lesson.id)


def verify_certificate(request, certificate_code):
    cert = ArticulationCertificate.objects.select_related("user", "course").filter(
        certificate_code__iexact=certificate_code.strip()
    ).first()
    return render(
        request,
        "articulation/verify_certificate.html",
        {
            "certificate": cert,
            "queried_code": certificate_code.strip(),
        },
    )


def certificate_pdf_download(request, certificate_code):
    """Generate a localized PDF Certificate in the learner's active language."""
    cert = get_object_or_404(
        ArticulationCertificate.objects.select_related("user", "course"),
        certificate_code__iexact=certificate_code.strip(),
    )
    lang = (request.GET.get("lang") or dj_translation.get_language() or "en").split("-")[0].lower()
    learner_name = cert.user.get_full_name() or cert.user.username
    verify_url = request.build_absolute_uri(reverse("articulation:verify_certificate", args=[cert.certificate_code]))

    cert_labels = {
        "en": ("SKILLSCONTINUA ACADEMY", "CERTIFICATE OF ARTICULATION MASTERY", "This certifies that", "has successfully completed practical vocal mastery assessments and earned:", "Credential ID", "Issued Date", "Verify Online"),
        "fr": ("ACADÉMIE SKILLSCONTINUA", "CERTIFICAT DE MAÎTRISE EN ARTICULATION", "Ceci certifie que", "a validé avec succès les évaluations pratiques et obtenu :", "ID du Certificat", "Date de Délivrance", "Vérifier en Ligne"),
        "es": ("ACADEMIA SKILLSCONTINUA", "CERTIFICADO DE DOMINIO EN ARTICULACIÓN", "Se certifica que", "ha completado con éxito las evaluaciones prácticas y obtenido:", "ID de Credencial", "Fecha de Emisión", "Verificar en Línea"),
        "pt": ("ACADEMIA SKILLSCONTINUA", "CERTIFICADO DE MAESTRIA EM ARTICULAÇÃO", "Certifica-se que", "concluiu com êxito as avaliações práticas e conquistou:", "ID da Credencial", "Data de Emissão", "Verificar Online"),
        "sw": ("CHUO CHA SKILLSCONTINUA", "CHETI CHA UMAHIRI WA MATAMSHI NA HOTUBA", "Hii inathibitisha kuwa", "amekamilisha tathmini za vitendo kwa mafanikio na kutunukiwa:", "Nambari ya Cheti", "Tarehe ya Kutolewa", "Thibitisha Mtandaoni"),
        "ar": ("أكاديمية سكيلز كونتينوا", "شهادة إتقان النطق والتواصل المهني", "تشهد هذه الوثيقة بأن", "قد أتم بنجاح التقييمات العملية وحصل على:", "رمز الشهادة", "تاريخ الإصدار", "التحقق عبر الإنترنت"),
        "ig": ("ỤLỌ AKWỤKWỌ SKILLSCONTINUA", "ASAMBODO ỌKACHAMARA NKWUPỤTA OKWU", "Nke a na-egosi na", "emechala nyocha nka n'ụzọ gara nke ọma ma nweta:", "Koodu Asambodo", "Ụbọchị Enyere", "Nyochaa n'Ịntanetị"),
    }
    org_lbl, title_lbl, cert_that, earned_lbl, id_lbl, date_lbl, ver_lbl = cert_labels.get(lang, cert_labels["en"])

    try:
        from reportlab.lib.pagesizes import landscape, A4
        from reportlab.pdfgen import canvas

        buf = BytesIO()
        c = canvas.Canvas(buf, pagesize=landscape(A4))
        w, h = landscape(A4)

        # Border frame
        c.setStrokeColorRGB(0.08, 0.25, 0.45)
        c.setLineWidth(4)
        c.rect(28, 28, w - 56, h - 56)
        c.setLineWidth(1)
        c.rect(36, 36, w - 72, h - 72)

        c.setFont("Helvetica-Bold", 14)
        c.drawCentredString(w / 2, h - 90, org_lbl)

        c.setFont("Helvetica-Bold", 24)
        c.drawCentredString(w / 2, h - 135, title_lbl)

        c.setFont("Helvetica", 13)
        c.drawCentredString(w / 2, h - 185, cert_that)

        c.setFont("Helvetica-Bold", 26)
        c.drawCentredString(w / 2, h - 230, learner_name)

        c.setFont("Helvetica", 13)
        c.drawCentredString(w / 2, h - 275, earned_lbl)

        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(w / 2, h - 315, cert.credential_title[:90])

        c.setFont("Helvetica", 11)
        c.drawCentredString(w / 2, h - 380, f"{id_lbl}: {cert.certificate_code}   |   {date_lbl}: {cert.issued_at.strftime('%Y-%m-%d')}")
        c.setFont("Helvetica", 9)
        c.drawCentredString(w / 2, h - 410, f"{ver_lbl}: {verify_url}")

        c.showPage()
        c.save()
        buf.seek(0)
        resp = HttpResponse(buf.read(), content_type="application/pdf")
        resp["Content-Disposition"] = f'attachment; filename="{cert.certificate_code}-{lang}.pdf"'
        return resp
    except Exception:
        # Clean fallback if reportlab is not installed
        txt = (
            f"{org_lbl}\n{title_lbl}\n\n{cert_that}: {learner_name}\n"
            f"{earned_lbl}\n{cert.credential_title}\n\n"
            f"{id_lbl}: {cert.certificate_code}\n{date_lbl}: {cert.issued_at.strftime('%Y-%m-%d')}\n"
            f"{ver_lbl}: {verify_url}\n"
        )
        resp = HttpResponse(txt, content_type="text/plain; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="{cert.certificate_code}-{lang}.txt"'
        return resp


def lesson_audio_stream(request, pk):
    lesson = get_object_or_404(ArticulationLesson, pk=pk)
    lang = (request.GET.get("lang") or dj_translation.get_language() or "en").split("-")[0].lower()
    with dj_translation.override(lang):
        lesson_loc = ArticulationLesson.objects.get(pk=lesson.pk)
        narration = (
            f"{lesson_loc.title}. "
            f"{lesson_loc.why_it_matters} "
            f"{lesson_loc.core_explanation} "
            f"{lesson_loc.speaking_exercise}"
        ).strip()

    gtts_lang_map = {
        "en": "en",
        "fr": "fr",
        "es": "es",
        "pt": "pt",
        "sw": "sw",
        "ar": "ar",
        "ig": "ig",
    }
    target_tts = gtts_lang_map.get(lang, "en")

    try:
        from gtts import gTTS
        buf = BytesIO()
        try:
            tts = gTTS(text=narration[:2800], lang=target_tts, slow=False)
            tts.write_to_fp(buf)
        except ValueError:
            tts = gTTS(text=narration[:2800], lang="sw" if lang == "ig" else "en", slow=False)
            tts.write_to_fp(buf)
        buf.seek(0)
        resp = HttpResponse(buf.read(), content_type="audio/mpeg")
        resp["Cache-Control"] = "public, max-age=86400"
        return resp
    except Exception as exc:
        return JsonResponse({"error": str(exc)}, status=503)


def free_lesson_notes_download(request, slug, lesson_id):
    """Allow downloadable study notes ONLY for free-tier / free-preview lessons (prevents Pro piracy)."""
    course = get_object_or_404(ArticulationCourse, slug=slug)
    lesson = get_object_or_404(ArticulationLesson, pk=lesson_id, module__course=course)
    if not (course.is_free_tier or lesson.is_free_preview):
        messages.warning(request, "Full downloadable notes are reserved for Foundation Free lessons. Pro lessons stream inside the Audio Studio.")
        return redirect("articulation:lesson_detail", slug=course.slug, lesson_id=lesson.id)

    lang = (request.GET.get("lang") or dj_translation.get_language() or "en").split("-")[0].lower()
    with dj_translation.override(lang):
        loc_course = ArticulationCourse.objects.get(pk=course.pk)
        loc_lesson = ArticulationLesson.objects.get(pk=lesson.pk)
        content = (
            f"SKILLSCONTINUA ACADEMY — FOUNDATION STUDY NOTES ({lang.upper()})\n"
            f"Course: {loc_course.title}\n"
            f"Lesson: {loc_lesson.title}\n"
            f"{'=' * 64}\n\n"
            f"LEARNING OBJECTIVES:\n{loc_lesson.learning_objectives}\n\n"
            f"WHY IT MATTERS:\n{loc_lesson.why_it_matters}\n\n"
            f"CORE EXPLANATION:\n{loc_lesson.core_explanation}\n\n"
            f"STEP-BY-STEP PRACTICE GUIDE:\n{loc_lesson.step_by_step_guide}\n\n"
            f"VOCAL & SPEAKING DRILL:\n{loc_lesson.speaking_exercise}\n\n"
            f"Continue all 36 lessons + verified PDF certificate at:\n"
            f"https://skillscontinua-hosting-1.onrender.com/articulation/pricing/\n"
        )
    resp = HttpResponse(content, content_type="text/plain; charset=utf-8")
    resp["Content-Disposition"] = f'attachment; filename="Skillscontinua-{loc_course.slug}-L{loc_lesson.id}-{lang}.txt"'
    return resp
