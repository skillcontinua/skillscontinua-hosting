from django.urls import path
from . import views

app_name = "partnerships"

urlpatterns = [
    path("", views.partners_hub_view, name="hub"),
    path("roadmap/", views.roadmap_catalog_view, name="roadmap"),
    path("roadmap/<slug:slug>/", views.course_prospectus_view, name="course_prospectus"),
    path("prospectus/export.csv", views.export_prospectus_csv_view, name="export_prospectus_csv"),
    path("prospectus/dossier/", views.export_prospectus_dossier_view, name="export_prospectus_dossier"),
    path("prospectus/sync/", views.sync_priority_curricula_view, name="sync_priority_curricula"),
    path("redeem-voucher/", views.redeem_voucher_view, name="redeem_voucher"),
    path("impact/<slug:slug>/", views.partner_impact_telemetry_view, name="partner_impact"),
    path("conversion-telemetry/", views.academy_conversion_telemetry_view, name="conversion_telemetry"),
    path("conversion-telemetry/export.csv", views.export_conversion_telemetry_csv_view, name="export_conversion_telemetry_csv"),
]