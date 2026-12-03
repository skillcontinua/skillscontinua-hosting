# C:\hosting\skillscontinua_hosting\articulation\urls.py
from django.urls import path
from . import views

app_name = "articulation"

urlpatterns = [
    path('lesson/<int:pk>/audio/', views.lesson_audio_stream, name='lesson_audio_stream'),
    path("", views.home, name="home"),
    path("course/<slug:slug>/", views.course_detail, name="course_detail"),
    path("course/<slug:slug>/lesson/<int:lesson_id>/", views.lesson_detail, name="lesson_detail"),
]