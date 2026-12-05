# File path: C:\hosting\skillscontinua_hosting\commerce\views.py
"""
Views for the Paystack checkout flow.

Flow:
    1. User clicks "Pay & Unlock" on course_detail → unlock_tier POST handler
       redirects them to checkout_view (Stage 3 will add this redirect).
    2. checkout_view shows the order summary + "Pay with Paystack" button.
    3. Clicking that button POSTs to paystack_initialize_view, which calls
       Paystack's API and redirects the browser to Paystack's checkout page.
    4. After payment, Paystack redirects the browser to paystack_callback_view.
    5. The callback verifies the transaction server-side, creates an Enrollment
       row with status="paid", and redirects to the success page.
    6. In parallel, Paystack POSTs to paystack_webhook_view server-to-server.
       The webhook verifies the signature and ALSO creates/updates the Enrollment
       (idempotent — if the callback already created it, the webhook finds it).

Only the callback fires in local dev (Paystack's servers can't reach 127.0.0.1).
Both paths must be idempotent so they don't double-create Enrollments.
"""
import logging
import uuid

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods, require_POST

from vocational.models import TradeCourse

from . import services
from .models import Enrollment, PriceTier

logger = logging.getLogger(__name__)


from django.core.paginator import Paginator
from django.db.models import Q
from vocational.models import TradeCategory


def commerce_index(request):
    """Public pricing & tier catalog for Vocational Tier 2 & Tier 3 tracks."""
    q = request.GET.get("q", "").strip()
    tier_filter = request.GET.get("tier", "").strip()
    cat_slug = request.GET.get("category", "").strip()

    qs = (
        PriceTier.objects.filter(is_active=True, price_amount__gt=0)
        .select_related("trade_course", "trade_course__category")
        .order_by("trade_course__category__name", "trade_course__title", "tier")
    )
    if q:
        qs = qs.filter(
            Q(trade_course__title__icontains=q)
            | Q(trade_course__category__name__icontains=q)
        )
    if tier_filter in ("tier_2", "tier_3"):
        qs = qs.filter(tier=tier_filter)
    if cat_slug:
        qs = qs.filter(trade_course__category__slug=cat_slug)

    paginator = Paginator(qs, 18)
    page_obj = paginator.get_page(request.GET.get("page"))
    categories = TradeCategory.objects.all().order_by("name")

    return render(request, "commerce/index.html", {
        "page_obj": page_obj,
        "categories": categories,
        "q": q,
        "tier_filter": tier_filter,
        "cat_slug": cat_slug,
        "total_offers": qs.count(),
    })


def _get_purchasable_tier_or_none(course: TradeCourse):
    """Return the PriceTier for this course's tier if it's active and priced.

    Returns None if:
      - This is a free tier (Tier 1) — should never reach checkout
      - No PriceTier row exists for this (course, tier)
      - The PriceTier row exists but is inactive
      - The PriceTier row exists but price_amount is 0
    """
    if course.is_free_tier or course.tier == "tier_1":
        return None
    return (
        PriceTier.objects.filter(
            trade_course=course,
            tier=course.tier,
            is_active=True,
            price_amount__gt=0,
        )
        .order_by("-updated_at")
        .first()
    )


@login_required
def checkout_view(request, course_slug):
    """
    GET: show the order page (course summary, price, "Pay with Paystack" button).
    POST is not accepted here — the "Pay" button is a separate form that POSTs
    to paystack_initialize_view.
    """
    course = get_object_or_404(TradeCourse, slug=course_slug)
    price = _get_purchasable_tier_or_none(course)

    if price is None:
        messages.warning(
            request,
            "This tier is not currently purchasable. It may be free, unpriced, "
            "or temporarily unavailable.",
        )
        return redirect("vocational:course_detail", slug=course.slug)

    # If the user already has an active Enrollment, skip checkout.
    existing = Enrollment.objects.filter(
        user=request.user,
        trade_course=course,
        tier=course.tier,
        status="paid",
        revoked_at__isnull=True,
    ).first()
    if existing and existing.is_active:
        messages.info(
            request,
            f"You already have access to {course.title} ({course.get_tier_display()}).",
        )
        return redirect("vocational:course_detail", slug=course.slug)

    context = {
        "course": course,
        "price": price,
    }
    return render(request, "commerce/checkout.html", context)


@login_required
@require_POST
def paystack_initialize_view(request):
    """
    POST: create a Paystack transaction and redirect the browser to Paystack.

    Expected POST fields:
        course_slug — the slug of the course being purchased
        tier        — the tier string (sanity check against course.tier)

    On success: 302 redirect to Paystack's authorization_url
    On failure: redirect back to checkout with an error message
    """
    course_slug = request.POST.get("course_slug", "").strip()
    tier = request.POST.get("tier", "").strip()

    if not course_slug:
        messages.error(request, "Missing course information.")
        return redirect("vocational:course_list")

    course = get_object_or_404(TradeCourse, slug=course_slug)

    if tier and tier != course.tier:
        messages.error(request, "Tier mismatch. Please try again.")
        return redirect("commerce:checkout", course_slug=course.slug)

    price = _get_purchasable_tier_or_none(course)
    if price is None:
        messages.error(request, "This tier is not currently purchasable.")
        return redirect("vocational:course_detail", slug=course.slug)

    reference = services.generate_reference(
        request.user.id, course.id, course.tier
    )
    callback_url = services.build_callback_url()

    try:
        result = services.initialize_transaction(
            email=request.user.email or f"user{request.user.id}@skillscontinua.local",
            amount_kobo=services.ngn_to_kobo(price.price_amount),
            reference=reference,
            callback_url=callback_url,
            metadata={
                "user_id": request.user.id,
                "course_id": course.id,
                "course_slug": course.slug,
                "tier": course.tier,
                "price_ngn": str(price.price_amount),
            },
        )
    except services.PaystackError as exc:
        logger.exception("Paystack initialize failed")
        messages.error(
            request,
            f"We couldn't start the payment: {exc}. Please try again or contact support.",
        )
        return redirect("commerce:checkout", course_slug=course.slug)

    authorization_url = result.get("authorization_url")
    if not authorization_url:
        messages.error(request, "Paystack did not return a checkout URL.")
        return redirect("commerce:checkout", course_slug=course.slug)

    return redirect(authorization_url)


@login_required
def paystack_callback_view(request):
    """
    GET: Paystack redirects the browser here after payment.

    Query params: ?reference=...&trxref=...
    (Both are the same value — Paystack sends both for legacy compatibility.)

    We MUST verify the reference server-side. Do not trust the query string alone.
    """
    reference = (
        request.GET.get("reference") or request.GET.get("trxref") or ""
    ).strip()

    if not reference:
        messages.error(request, "No payment reference received.")
        return redirect("vocational:course_list")

    try:
        data = services.verify_transaction(reference)
    except services.PaystackError as exc:
        logger.exception("Paystack verify failed")
        messages.error(
            request,
            f"We couldn't verify your payment: {exc}. If you were charged, "
            "contact support with reference " + reference,
        )
        return render(
            request,
            "commerce/paystack_failed.html",
            {"reason": str(exc), "reference": reference},
        )

    status = (data.get("status") or "").lower()
    amount_kobo = data.get("amount") or 0
    metadata = data.get("metadata") or {}

    if status != "success":
        logger.warning("Callback received non-success status: %s (ref=%s)", status, reference)
        return render(
            request,
            "commerce/paystack_failed.html",
            {"reason": f"Payment not completed (status: {status}).", "reference": reference},
        )

    # Locate the course and price tier from metadata (written during initialize).
    course_id = metadata.get("course_id")
    tier = metadata.get("tier")
    if not course_id or not tier:
        logger.error("Callback: missing metadata for ref=%s", reference)
        return render(
            request,
            "commerce/paystack_failed.html",
            {"reason": "Payment succeeded but order details are missing.", "reference": reference},
        )

    try:
        course = TradeCourse.objects.get(id=course_id)
    except TradeCourse.DoesNotExist:
        logger.error("Callback: course %s no longer exists (ref=%s)", course_id, reference)
        return render(
            request,
            "commerce/paystack_failed.html",
            {"reason": "The course you paid for is no longer available.", "reference": reference},
        )

    # Idempotent enrollment: update_or_create avoids double-creating on retry.
    enrollment, created = Enrollment.objects.update_or_create(
        user=request.user,
        trade_course=course,
        tier=tier,
        defaults={
            "amount_paid": services.kobo_to_ngn(amount_kobo),
            "currency": "NGN",
            "payment_reference": reference,
            "payment_gateway": "paystack",
            "status": "paid",
        },
    )
    enrollment.mark_paid(
        reference=reference,
        gateway="paystack",
        amount=services.kobo_to_ngn(amount_kobo),
    )

    logger.info(
        "Enrollment %s for user=%s course=%s tier=%s ref=%s",
        "created" if created else "updated",
        request.user.id,
        course.slug,
        tier,
        reference,
    )

    return render(
        request,
        "commerce/paystack_success.html",
        {
            "course": course,
            "enrollment": enrollment,
            "reference": reference,
            "amount_ngn": enrollment.amount_paid,
        },
    )


@csrf_exempt
@require_POST
def paystack_webhook_view(request):
    """
    POST: Paystack calls this server-to-server when a transaction succeeds.

    In production this is the RELIABLE confirmation — the callback can be lost
    if the user closes the browser before Paystack redirects back.

    In local dev this NEVER fires, because Paystack's servers can't reach
    127.0.0.1. That's fine — the callback path handles the flow end-to-end
    for local testing.

    Always return 200 quickly, even on internal errors, so Paystack doesn't
    keep retrying. Log the error server-side for investigation.
    """
    signature = request.headers.get("x-paystack-signature", "")
    if not services.verify_webhook_signature(request.body, signature):
        logger.warning("Webhook signature verification failed")
        return HttpResponse(status=401)

    import json
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        logger.error("Webhook: invalid JSON")
        return HttpResponse(status=400)

    event = payload.get("event", "")
    data = payload.get("data") or {}

    if event != "charge.success":
        # We only care about successful charges — return 200 for all other events.
        return HttpResponse(status=200)

    reference = data.get("reference") or ""
    metadata = data.get("metadata") or {}
    amount_kobo = data.get("amount") or 0

    course_id = metadata.get("course_id")
    tier = metadata.get("tier")
    user_id = metadata.get("user_id")

    if not (reference and course_id and tier and user_id):
        logger.error("Webhook: missing fields in charge.success payload")
        return HttpResponse(status=200)

    from django.contrib.auth import get_user_model
    from .models import Enrollment
    User = get_user_model()

    try:
        user = User.objects.get(id=user_id)
        course = TradeCourse.objects.get(id=course_id)
    except (User.DoesNotExist, TradeCourse.DoesNotExist):
        logger.error("Webhook: user or course no longer exists")
        return HttpResponse(status=200)

    enrollment, created = Enrollment.objects.update_or_create(
        user=user,
        trade_course=course,
        tier=tier,
        defaults={
            "amount_paid": services.kobo_to_ngn(amount_kobo),
            "currency": "NGN",
            "payment_reference": reference,
            "payment_gateway": "paystack",
            "status": "paid",
        },
    )
    if not created:
        enrollment.mark_paid(
            reference=reference,
            gateway="paystack",
            amount=services.kobo_to_ngn(amount_kobo),
        )

    logger.info(
        "Webhook enrollment %s for user=%s course=%s tier=%s ref=%s",
        "created" if created else "updated",
        user.id,
        course.slug,
        tier,
        reference,
    )

    return HttpResponse(status=200)