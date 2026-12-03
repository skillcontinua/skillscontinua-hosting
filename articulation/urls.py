from django.urls import path
from . import views

app_name = "articulation"

urlpatterns = [
    path("", views.home, name="home"),
    path("pricing/", views.pricing, name="pricing"),
    path("checkout/<slug:plan_slug>/", views.checkout_plan, name="checkout_plan"),
    path("payment/verify/", views.payment_verify, name="payment_verify"),
    path("webhook/paystack/", views.paystack_webhook, name="paystack_webhook"),
    path("verify/<str:certificate_code>/", views.verify_certificate, name="verify_certificate"),
    path("certificate/<str:certificate_code>/pdf/", views.certificate_pdf_download, name="certificate_pdf_download"),
    path("lesson/<int:pk>/audio/", views.lesson_audio_stream, name="lesson_audio_stream"),
    path("course/<slug:slug>/", views.course_detail, name="course_detail"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/", views.lesson_detail, name="lesson_detail"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/complete/", views.mark_lesson_complete, name="mark_lesson_complete"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/notes/", views.free_lesson_notes_download, name="free_lesson_notes_download"),
]
