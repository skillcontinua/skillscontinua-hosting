from django.urls import path
from core import academy_views

app_name = "andragogy"

urlpatterns = [
    path("", academy_views.framework_home, {"framework_key": "andragogy"}, name="home"),
    path("pricing/", academy_views.framework_pricing, {"framework_key": "andragogy"}, name="pricing"),
    path("checkout/<slug:plan_slug>/", academy_views.framework_checkout, {"framework_key": "andragogy"}, name="checkout_plan"),
    path("payment/verify/", academy_views.framework_payment_verify, {"framework_key": "andragogy"}, name="payment_verify"),
    path("verify/<str:certificate_code>/", academy_views.framework_verify_certificate, {"framework_key": "andragogy"}, name="verify_certificate"),
    path("certificate/<str:certificate_code>/pdf/", academy_views.framework_certificate_pdf, {"framework_key": "andragogy"}, name="certificate_pdf_download"),
    path("lesson/<int:pk>/audio/", academy_views.framework_audio_stream, {"framework_key": "andragogy"}, name="lesson_audio_stream"),
    path("course/<slug:slug>/", academy_views.framework_course_detail, {"framework_key": "andragogy"}, name="course_detail"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/", academy_views.framework_lesson_detail, {"framework_key": "andragogy"}, name="lesson_detail"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/complete/", academy_views.framework_mark_complete, {"framework_key": "andragogy"}, name="mark_lesson_complete"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/notes/", academy_views.framework_free_notes, {"framework_key": "andragogy"}, name="free_lesson_notes_download"),
]
