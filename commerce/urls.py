# File path: C:\hosting\skillscontinua_hosting\commerce\urls.py
from django.urls import path

from . import views

app_name = "commerce"

urlpatterns = [
    path(
        "",
        views.commerce_index,
        name="index",
    ),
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
