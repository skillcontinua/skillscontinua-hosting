# C:\hosting\skillscontinua_hosting\partnerships\urls.py
from django.urls import path
from . import views

app_name = "partnerships"

urlpatterns = [
    path("", views.partners_hub_view, name="hub"),
    path("roadmap/", views.roadmap_catalog_view, name="roadmap"),
    path("roadmap/<slug:slug>/", views.course_prospectus_view, name="course_prospectus"),
    path("redeem-voucher/", views.redeem_voucher_view, name="redeem_voucher"),
    path("impact/<slug:slug>/", views.partner_impact_telemetry_view, name="partner_impact"),
]