from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from django.urls import re_path
import os

# Admin site branding
admin.site.site_header = '童心艺术殿 - 后台管理'
admin.site.site_title = '童心艺术殿管理后台'
admin.site.index_title = '管理中心'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('artworks.urls')),
    path('api/auth/', include('users.urls')),
    path('api/courses/', include('courses.urls')),
    path('api/jobs/', include('jobs.urls')),
    path('api/siteconfig/', include('siteconfig.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Serve static files in development (fallback for runserver)
    urlpatterns += [
        re_path(r'^static/(?P<path>.*)$', serve, {
            'document_root': settings.STATIC_ROOT,
        }),
    ]
