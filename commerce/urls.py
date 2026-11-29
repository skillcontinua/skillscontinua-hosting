# File path: C:\hosting\skillscontinua_hosting\commerce\urls.py
"""
URL routes for the commerce app.

Wired into the project at /commerce/ via skillscontinua_core/urls.py:
    path('commerce/', include('commerce.urls'))

The four routes:
    /commerce/checkout/<slug>/      → checkout_view (GET, show order page)
    /commerce/paystack/initialize/  → paystack_initialize_view (POST, create Paystack txn)
    /commerce/paystack/callback/    → paystack_callback_view (Paystack redirects here)
    /commerce/paystack/webhook/     → paystack_webhook_view (Paystack server-to-server POST)
"""
from django.urls import path

from . import views

app_name = "commerce"

urlpatterns = [
    path(
        "checkout/<slug:course_slug>/",
        views.checkout_view,
        name="checkout",
    ),
    path(
        "paystack/initialize/",
        views.paystack_initialize_view,
        name="paystack_initialize",
    ),
    path(
        "paystack/callback/",
        views.paystack_callback_view,
        name="paystack_callback",
    ),
    path(
        "paystack/webhook/",
        views.paystack_webhook_view,
        name="paystack_webhook",
    ),
]