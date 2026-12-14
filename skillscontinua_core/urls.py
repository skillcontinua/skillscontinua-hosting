# C:\hosting\skillscontinua_hosting\skillscontinua_core\urls.py
from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.generic.base import RedirectView
from vocational.views import vocational_job_sheet_view
from articulation.views import paystack_webhook
from skillscontinua_core.seo import html_sitemap_view, robots_txt_view, sitemap_xml_view, submit_visitor_feedback_view

# Non-translated global endpoints (Admin panel, language switcher, and job sheet media)

from django.http import HttpResponse, JsonResponse

def service_worker_js(request):
    js = """const CACHE_NAME = 'skillscontinua-offline-v1';
const CORE_URLS = [
  '/',
  '/vocational/',
  '/vocational/pathway/',
  '/vocational/windows-basic-digital-readiness-t1/',
  '/vocational/windows-computer-husbandry-software-t2/',
  '/vocational/windows-malware-defense-digital-mastery-t3/'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(CORE_URLS)).catch(() => null)
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response && response.status === 200) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
        }
        return response;
      })
      .catch(() => caches.match(event.request))
  );
});
"""
    return HttpResponse(js, content_type='application/javascript; charset=utf-8')

def manifest_webmanifest(request):
    return JsonResponse({
        "name": "SkillsContinua Offline TVET & Digital Literacy Lab",
        "short_name": "SkillsContinua",
        "start_url": "/vocational/",
        "display": "standalone",
        "background_color": "#0f172a",
        "theme_color": "#1d4ed8",
        "description": "Offline-capable multilingual vocational training, Windows digital literacy, and self-employment platform."
    }, content_type='application/manifest+json; charset=utf-8')

def google_site_verification_view(request, token):
    filename = f"google{token}.html"
    return HttpResponse(
        f"google-site-verification: {filename}",
        content_type="text/html; charset=utf-8",
    )

urlpatterns = [
    re_path(r'^google(?P<token>[a-f0-9]{16})\.html$', google_site_verification_view, name='google_site_verification'),
    path("sw.js", service_worker_js, name="service_worker_js"),
    path("manifest.webmanifest", manifest_webmanifest, name="manifest_webmanifest"),
    path("sitemap.xml", sitemap_xml_view, name="sitemap_xml"),
    path("robots.txt", robots_txt_view, name="robots_txt"),
    path("feedback/submit/", submit_visitor_feedback_view, name="submit_visitor_feedback"),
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
    re_path(r'^partnerships/(?P<subpath>.*)$', RedirectView.as_view(url='/partners/%(subpath)s', permanent=True, query_string=True)),
]

# Localized/Translated URL patterns for your 7 languages
urlpatterns += i18n_patterns(
    path('', include('core.urls')),
    path('sitemap/', html_sitemap_view, name='html_sitemap'),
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