# C:\hosting\skillscontinua_hosting\skillscontinua_core\urls.py
from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from vocational.views import vocational_job_sheet_view
from articulation.views import paystack_webhook

# Non-translated global endpoints (Admin panel, language switcher, and job sheet media)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('i18n/', include('django.conf.urls.i18n')),
    path('articulation/webhook/paystack/', paystack_webhook, name='global_articulation_paystack_webhook'),
    path(
        'media/vocational/resources/<str:filename>/',
        vocational_job_sheet_view,
        name='vocational_media_job_sheet_slash',
    ),
    path(
        'media/vocational/resources/<str:filename>',
        vocational_job_sheet_view,
        name='vocational_media_job_sheet',
    ),
    path('partners/', include('partnerships.urls')),
]

# Localized/Translated URL patterns for your 7 languages
urlpatterns += i18n_patterns(
    path('', include('core.urls')),
    path('accounts/', include('accounts.urls')),
    path('pedagogy/', include('pedagogy.urls')),
    path('andragogy/', include('andragogy.urls')),
    path('heutagogy/', include('heutagogy.urls')),
    path('cybergogy/', include('cybergogy.urls')),
    path('vocational/', include('vocational.urls')),
    path('village/', include('village.urls')),
    path('assessments/', include('assessments.urls')),
    path('commerce/', include('commerce.urls')),
    path('articulation/', include('articulation.urls')),
    prefix_default_language=False,
)

# Media files routing for local testing
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)