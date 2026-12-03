from django.urls import path
from core import academy_views

app_name = "heutagogy"

urlpatterns = [
    path("", academy_views.framework_home, {"framework_key": "heutagogy"}, name="home"),
    path("pricing/", academy_views.framework_pricing, {"framework_key": "heutagogy"}, name="pricing"),
    path("checkout/<slug:plan_slug>/", academy_views.framework_checkout, {"framework_key": "heutagogy"}, name="checkout_plan"),
    path("payment/verify/", academy_views.framework_payment_verify, {"framework_key": "heutagogy"}, name="payment_verify"),
    path("verify/<str:certificate_code>/", academy_views.framework_verify_certificate, {"framework_key": "heutagogy"}, name="verify_certificate"),
    path("certificate/<str:certificate_code>/pdf/", academy_views.framework_certificate_pdf, {"framework_key": "heutagogy"}, name="certificate_pdf_download"),
    path("lesson/<int:pk>/audio/", academy_views.framework_audio_stream, {"framework_key": "heutagogy"}, name="lesson_audio_stream"),
    path("course/<slug:slug>/", academy_views.framework_course_detail, {"framework_key": "heutagogy"}, name="course_detail"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/", academy_views.framework_lesson_detail, {"framework_key": "heutagogy"}, name="lesson_detail"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/complete/", academy_views.framework_mark_complete, {"framework_key": "heutagogy"}, name="mark_lesson_complete"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/notes/", academy_views.framework_free_notes, {"framework_key": "heutagogy"}, name="free_lesson_notes_download"),
]
