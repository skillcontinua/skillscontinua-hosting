# File path: C:\hosting\skillscontinua_hosting\core\views.py
from django.shortcuts import render
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from vocational.models import TradeCourse
from pedagogy.models import PedagogicCourse
from andragogy.models import AndragogicCourse
from heutagogy.models import HeutagogicCourse
from cybergogy.models import CybergogicCourse
from articulation.models import ArticulationCourse
from village.models import CommunityPost, MediaStream, ForumTopic, SocialChannel, MonetizationOffer
from partnerships.models import RoadmapCourse, TrainingHub


def _build_balanced_featured_courses():
    cards = []

    # 1. Diverse Vocational Flagships (1 per distinct category, avoiding duplicate tiers)
    seen_cats = set()
    for c in TradeCourse.objects.filter(is_featured=True).select_related("category").order_by("category__name", "tier"):
        if c.category_id in seen_cats:
            continue
        seen_cats.add(c.category_id)
        cards.append({
            "pillar_prefix": _("Vocational & Trade"),
            "pillar_badge": c.category.name,
            "badge_class": "bg-primary",
            "title": c.title,
            "description": c.description,
            "tools": c.required_tools,
            "duration_hours": c.duration_hours,
            "level": c.level,
            "url": reverse("vocational:course_detail", kwargs={"slug": c.slug}),
            "catalog_url": reverse("vocational:course_list"),
        })
        if len(cards) >= 4:
            break

    # 2. Representative Flagship Courses from Cybergogy, Pedagogy, Andragogy, Heutagogy & Articulation
    pillar_specs = [
        (_("Cybergogy & Tech"), "bg-info text-dark", CybergogicCourse, "cybergogy:course_detail", "cybergogy:home"),
        (_("Pedagogy"), "bg-success", PedagogicCourse, "pedagogy:course_detail", "pedagogy:home"),
        (_("Andragogy & Business"), "bg-warning text-dark", AndragogicCourse, "andragogy:course_detail", "andragogy:home"),
        (_("Heutagogy"), "bg-dark", HeutagogicCourse, "heutagogy:course_detail", "heutagogy:home"),
        (_("Articulation & Speech"), "bg-secondary", ArticulationCourse, "articulation:course_detail", "articulation:home"),
    ]
    for label, badge_cls, Model, detail_name, home_name in pillar_specs:
        for obj in Model.objects.order_by("id")[:2]:
            cards.append({
                "pillar_prefix": "",
                "pillar_badge": label,
                "badge_class": badge_cls,
                "title": obj.title,
                "description": obj.description,
                "tools": obj.required_tools,
                "duration_hours": obj.duration_hours,
                "level": obj.level,
                "url": reverse(detail_name, kwargs={"slug": obj.slug}),
                "catalog_url": reverse(home_name),
            })

    return cards


def home_view(request):
    context = {
        "featured_trades": TradeCourse.objects.filter(is_featured=True)[:6],
        "balanced_featured_courses": _build_balanced_featured_courses(),
        "latest_posts": CommunityPost.objects.filter(is_published=True)[:3],
        "media_streams": MediaStream.objects.filter(is_featured=True)[:3],
        "forum_topics": ForumTopic.objects.all()[:3],
        "social_channels": SocialChannel.objects.filter(is_active=True),
        "monetization_offers": MonetizationOffer.objects.filter(is_active=True),
        "seeking_sponsor_tracks": RoadmapCourse.objects.filter(development_status="seeking_sponsor")[:4],
        "pilot_hubs": TrainingHub.objects.filter(is_active=True)[:2],
    }
    return render(request, "core/home.html", context)
