from django.urls import path
from app_diploma_members.views import *

urlpatterns = [
    path("login_user", login_user, name="login"),
    path("logout_user", logout_user, name="logout"),
]
