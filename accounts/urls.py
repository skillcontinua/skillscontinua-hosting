# File path: C:\hosting\skillscontinua_hosting\accounts\urls.py
from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("", views.profile, name="dashboard"),
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("login/", views.CustomLoginView.as_view(), name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/", views.profile, name="profile"),
]
