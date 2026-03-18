"""
Main URL configuration for oneg8-django.
All /api/* routes delegate to the respective Django app.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Auth endpoints: /api/auth/*
    path('api/auth/', include('auth_app.urls')),

    # DataG8 cloud storage: /api/datag8/*
    path('api/datag8/', include('datag8.urls')),

    # Messaging / E2E chat: /api/messages/* and /api/chats/*
    path('api/', include('messaging.urls')),

    # Users / profiles: /api/users/* and /api/profile/*
    path('api/', include('users.urls')),

    # Vault / G8Shield: /api/vault/*
    path('api/vault/', include('vault.urls')),

    # Posts / social: /api/posts/*
    path('api/posts/', include('posts.urls')),

    # Meetings / video calls: /api/meetings/*
    path('api/meetings/', include('meetings.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
