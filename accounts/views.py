# File path: C:\hosting\skillscontinua_hosting\accounts\views.py
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView

from articulation.models import ArticulationCertificate, ArticulationEnrollment
from assessments.models import Certificate, CompetencyTranscript, UserProgress
from commerce.models import Enrollment
from core.models import FrameworkCertificate, FrameworkEnrollment

from .forms import SignUpForm, LoginForm
from .models import User


class SignUpView(CreateView):
    model = User
    form_class = SignUpForm
    template_name = "accounts/signup.html"
    success_url = reverse_lazy("accounts:profile")

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("accounts:profile")
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return self.get_redirect_url() or reverse_lazy("accounts:profile")


@login_required
def profile(request):
    user = request.user
    vocational_enrollments = (
        Enrollment.objects.filter(user=user, status="paid", revoked_at__isnull=True)
        .select_related("trade_course", "trade_course__category")
        .order_by("-granted_at", "-created_at")
    )
    vocational_progress = (
        UserProgress.objects.filter(user=user)
        .select_related("trade_course")
        .order_by("-last_activity")
    )
    framework_enrollments = FrameworkEnrollment.objects.filter(
        user=user, status="active"
    ).order_by("-activated_at", "-created_at")
    framework_certificates = FrameworkCertificate.objects.filter(user=user).order_by("-issued_at")

    articulation_enrollments = (
        ArticulationEnrollment.objects.filter(user=user, status="active")
        .select_related("course", "plan")
        .order_by("-activated_at", "-created_at")
    )
    articulation_certificates = (
        ArticulationCertificate.objects.filter(user=user)
        .select_related("course")
        .order_by("-issued_at")
    )

    vocational_certificates = (
        Certificate.objects.filter(user=user, is_revoked=False)
        .select_related("trade_course")
        .order_by("-issued_at")
    )
    transcripts = (
        CompetencyTranscript.objects.filter(user=user)
        .select_related("trade_course")
        .order_by("-issued_at")
    )

    total_active_tracks = (
        vocational_enrollments.count()
        + framework_enrollments.count()
        + articulation_enrollments.count()
    )
    total_certificates = (
        vocational_certificates.count()
        + framework_certificates.count()
        + articulation_certificates.count()
    )

    return render(request, "accounts/profile.html", {
        "user_obj": user,
        "vocational_enrollments": vocational_enrollments,
        "vocational_progress": vocational_progress,
        "framework_enrollments": framework_enrollments,
        "framework_certificates": framework_certificates,
        "articulation_enrollments": articulation_enrollments,
        "articulation_certificates": articulation_certificates,
        "vocational_certificates": vocational_certificates,
        "transcripts": transcripts,
        "total_active_tracks": total_active_tracks,
        "total_certificates": total_certificates,
    })


def logout_view(request):
    """Simple GET/POST logout that works without a form."""
    logout(request)
    return redirect("accounts:login")
