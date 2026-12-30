from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('accounts.urls')),
    path('problems/', include('problems.urls')),path(
    'investigations/',
    include('investigations.urls')
),
    path('solutions/', include('solutions.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )