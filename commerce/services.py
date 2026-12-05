# File path: C:\hosting\skillscontinua_hosting\commerce\services.py
"""
Paystack API client for SkillsContinua.

This module is the ONLY place that talks to Paystack. Views should call
functions in this file, not the Paystack API directly, so that:
  - The Paystack API surface is documented in one place
  - If Paystack's API changes, we fix one file
  - The API can be mocked in tests

Requires in settings.py (loaded from .env via python-dotenv):
    PAYSTACK_SECRET_KEY        (server-side secret, sk_test_... or sk_live_...)
    PAYSTACK_PUBLIC_KEY        (browser-safe public key, pk_test_... or pk_live_...)
    PAYSTACK_CALLBACK_BASE_URL (e.g. "http://127.0.0.1:8000" in dev,
                                 "https://app.skillscontinua.com" in prod)

Paystack docs: https://paystack.com/docs/api/
Amounts are always sent in the smallest currency unit — kobo for NGN
(1 NGN = 100 kobo). Never send NGN directly to the API.
"""
import hashlib
import hmac
import logging
import uuid
from decimal import Decimal, ROUND_HALF_UP

import requests
from django.conf import settings

logger = logging.getLogger(__name__)

PAYSTACK_API_BASE = "https://api.paystack.co"
REQUEST_TIMEOUT_SECONDS = 15


class PaystackError(Exception):
    """Raised when Paystack's API returns an error, is unreachable, or is misconfigured."""


# ------------------------------------------------------------------------------
# Internal helpers
# ------------------------------------------------------------------------------
def _headers() -> dict:
    """Build the Authorization header for a Paystack API call.

    Raises PaystackError if the secret key is not configured — better to fail
    fast with a clear message than to send an unauthenticated request.
    """
    secret = getattr(settings, "PAYSTACK_SECRET_KEY", "") or ""
    if not secret:
        raise PaystackError(
            "PAYSTACK_SECRET_KEY is not set. Add it to your .env file and restart the server."
        )
    return {
        "Authorization": f"Bearer {secret}",
        "Content-Type": "application/json",
    }


def _parse_response(response: requests.Response, action: str) -> dict:
    """Extract the `data` dict from a Paystack API response.

    Paystack wraps successful responses as {"status": true, "message": "...", "data": {...}}.
    Anything else (network error, 4xx, 5xx, status=false) is raised as PaystackError.
    """
    try:
        payload = response.json()
    except ValueError as exc:
        raise PaystackError(
            f"Paystack returned non-JSON for {action} (HTTP {response.status_code}): "
            f"{response.text[:200]}"
        ) from exc

    if not response.ok or not payload.get("status"):
        message = payload.get("message") or f"HTTP {response.status_code}"
        logger.error("Paystack %s failed: %s", action, message)
        raise PaystackError(f"Paystack {action} failed: {message}")

    return payload.get("data") or {}


# ------------------------------------------------------------------------------
# Public API
# ------------------------------------------------------------------------------
def ngn_to_kobo(amount_ngn) -> int:
    """Convert an NGN amount (Decimal, int, or str) to kobo (integer).

    Paystack expects the smallest currency unit, so ₦5,000.00 becomes 500000.
    Uses Decimal to avoid float rounding surprises.
    """
    dec = Decimal(str(amount_ngn))
    kobo = (dec * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    return int(kobo)


def kobo_to_ngn(amount_kobo) -> Decimal:
    """Convert kobo (integer) back to NGN (Decimal). Inverse of ngn_to_kobo.

    Used by the callback and webhook views to store the exact amount paid
    on the Enrollment row in NGN (₦) — matching the amount the user saw on
    the checkout page.
    """
    return (Decimal(str(amount_kobo)) / 100).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def initialize_transaction(
    *,
    email: str,
    amount_kobo: int,
    reference: str,
    callback_url: str,
    metadata: dict | None = None,
) -> dict:
    """Create a Paystack transaction and return the authorization URL.

    Args:
        email:        Customer email (required by Paystack).
        amount_kobo:  Amount in kobo (NGN × 100). Use ngn_to_kobo() to compute it.
        reference:    Unique reference for this transaction. We generate it
                      (see generate_reference below) so we can correlate the
                      Paystack callback/webhook back to our Enrollment row.
        callback_url: Full URL Paystack redirects the user to after payment.
        metadata:     Optional dict — we pass {course_id, user_id, tier} so the
                      webhook can identify which Enrollment to create.

    Returns:
        {
            "authorization_url": "https://checkout.paystack.com/...",
            "access_code": "...",
            "reference": "...",
        }

    Raises:
        PaystackError on network failure, API error, or missing secret key.
    """
    url = f"{PAYSTACK_API_BASE}/transaction/initialize"
    payload = {
        "email": email,
        "amount": int(amount_kobo),
        "reference": reference,
        "callback_url": callback_url,
        "metadata": metadata or {},
    }

    try:
        response = requests.post(
            url, json=payload, headers=_headers(), timeout=REQUEST_TIMEOUT_SECONDS
        )
    except requests.RequestException as exc:
        logger.exception("Paystack network error during initialize")
        raise PaystackError(f"Network error contacting Paystack: {exc}") from exc

    return _parse_response(response, "initialize")


def verify_transaction(reference: str) -> dict:
    """Verify a Paystack transaction by reference.

    Always call this from the callback view — never trust the browser's query
    string alone. A user could fabricate ?reference=xxx&trxref=xxx, but they
    cannot make Paystack's API return status="success" for a reference that
    wasn't actually paid.

    Returns:
        {
            "status": "success" | "failed" | "abandoned" | "ongoing",
            "amount": int (in kobo),
            "reference": str,
            "customer": {"email": "..."},
            "metadata": dict,
            ...many more fields...
        }

    Raises:
        PaystackError on network failure or API error.
    """
    url = f"{PAYSTACK_API_BASE}/transaction/verify/{reference}"

    try:
        response = requests.get(url, headers=_headers(), timeout=REQUEST_TIMEOUT_SECONDS)
    except requests.RequestException as exc:
        logger.exception("Paystack network error during verify")
        raise PaystackError(f"Network error contacting Paystack: {exc}") from exc

    return _parse_response(response, "verify")


def verify_webhook_signature(payload_bytes: bytes, signature_header: str) -> bool:
    """Verify that a webhook POST actually came from Paystack.

    Paystack signs the raw request body with HMAC-SHA512 using your secret key.
    We recompute the same HMAC and compare using hmac.compare_digest (constant-
    time comparison, so a timing attack cannot guess the signature byte-by-byte).

    Returns:
        True if the signature matches; False otherwise (including missing key
        or missing header).
    """
    secret = getattr(settings, "PAYSTACK_SECRET_KEY", "") or ""
    if not secret or not signature_header:
        return False

    computed = hmac.new(
        secret.encode("utf-8"),
        payload_bytes,
        hashlib.sha512,
    ).hexdigest()

    return hmac.compare_digest(computed, signature_header)


def generate_reference(user_id: int, course_id: int, tier: str) -> str:
    """Generate a unique, readable transaction reference.

    Format: SC-<user>-<course>-<tier>-<8hex>
    Example: SC-42-7-TIER2-a1b2c3d4

    Uniqueness comes from the 8-hex suffix, not the prefix. The prefix is
    there so we can trace a payment back to a user/course/tier from the
    Paystack dashboard alone.
    """
    suffix = uuid.uuid4().hex[:8]
    tier_slug = tier.replace("tier_", "TIER").upper() if tier else "TIER"
    return f"SC-{user_id}-{course_id}-{tier_slug}-{suffix}"


def build_callback_url(request=None) -> str:
    """Build the callback URL Paystack redirects the browser to after payment."""
    configured = getattr(settings, "PAYSTACK_CALLBACK_BASE_URL", "").strip()
    if configured and "127.0.0.1" not in configured and "localhost" not in configured:
        return f"{configured.rstrip('/')}/commerce/paystack/callback/"
    if request is not None:
        return request.build_absolute_uri("/commerce/paystack/callback/")
    base = configured or "http://127.0.0.1:8000"
    return f"{base.rstrip('/')}/commerce/paystack/callback/"