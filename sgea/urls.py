from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from accounts.views import signup

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/signup/", signup, name="signup"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("users/", include(("accounts.urls", "users"), namespace="users")),
    path("perfil/", include(("accounts.profile_urls", "account"), namespace="account")),
    path("events/", include(("events.urls", "events"), namespace="events")),
    path("", RedirectView.as_view(pattern_name="events:list", permanent=False)),
    path("certificates/", include(("certificates.urls", "certificates"), namespace="certificates")),
    path("logs/", include(("audit.urls", "audit"), namespace="audit")),
]
