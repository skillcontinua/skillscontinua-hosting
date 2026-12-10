from .views import hub_dashboard_view
from .views import career_pathway_view
# File path: C:\hosting\skillscontinua_hosting\vocational\urls.py
from django.urls import path
from .views import (
    course_detail_view,
    course_list_view,
    lesson_detail_view,
    vocational_job_sheet_view,
)

app_name = 'vocational'

urlpatterns = [
    path("hub-dashboard/", hub_dashboard_view, name="hub_dashboard"),
    path("pathway/", career_pathway_view, name="career_pathway"),
    path('', course_list_view, name='course_list'),
    path('resources/<str:filename>/', vocational_job_sheet_view, name='job_sheet'),
    path('resources/<str:filename>', vocational_job_sheet_view, name='job_sheet_no_slash'),
    path('<slug:slug>/', course_detail_view, name='course_detail'),
    path('<slug:course_slug>/lesson/<int:lesson_id>/', lesson_detail_view, name='lesson_detail'),
]