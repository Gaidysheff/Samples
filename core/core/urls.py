from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("createx/", include("app_createx.urls")),
    path("finsweet/", include("app_finsweet.urls")),
]
