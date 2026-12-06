# File path: C:\hosting\skillscontinua_hosting\core\views.py
from django.shortcuts import render
from vocational.models import TradeCourse
from village.models import CommunityPost, MediaStream, ForumTopic, SocialChannel, MonetizationOffer
from partnerships.models import RoadmapCourse, TrainingHub

def home_view(request):
    context = {
        'featured_trades': TradeCourse.objects.filter(is_featured=True)[:6],
        'latest_posts': CommunityPost.objects.filter(is_published=True)[:3],
        'media_streams': MediaStream.objects.filter(is_featured=True)[:3],
        'forum_topics': ForumTopic.objects.all()[:3],
        'social_channels': SocialChannel.objects.filter(is_active=True),
        'monetization_offers': MonetizationOffer.objects.filter(is_active=True),
        'seeking_sponsor_tracks': RoadmapCourse.objects.filter(development_status='seeking_sponsor')[:4],
        'pilot_hubs': TrainingHub.objects.filter(is_active=True)[:2],
    }
    return render(request, 'core/home.html', context)