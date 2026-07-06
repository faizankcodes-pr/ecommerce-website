"""
Project-level URL configuration.
This file routes incoming web requests to the right app.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),   # Django's built-in admin panel
    path('', include('store.urls')),   # Everything else goes to our "store" app
]

# Serve uploaded/static files while developing (DEBUG=True)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / 'static')
