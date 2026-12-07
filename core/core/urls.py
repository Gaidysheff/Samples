from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("createx/", include("app_createx.urls")),
    path("finsweet/", include("app_finsweet.urls")),
    path("diploma/", include("app_diploma.urls")),
    path("diploma_members/", include("django.contrib.auth.urls")),
    path("diploma_members/", include("app_diploma_members.urls")),
]
