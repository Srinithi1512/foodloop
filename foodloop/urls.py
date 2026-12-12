from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("user_accounts.urls")),
    path("food/", include("food_donations.urls")),
    path("requests/", include("requests_app.urls")),
    path("dashboard/", include("main_dashboard.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)