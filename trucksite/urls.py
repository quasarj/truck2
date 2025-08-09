###############################################
# trucksite/urls.py
###############################################
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('videos/', include('videos.urls')),
]

# Serve uploaded files in dev; in prod you'd use nginx/X-Accel-Redirect
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
