"""Configuration principale des URL du projet Orange County Lettings.

Ce module assure le routage vers la page d'accueil,
les applications lettings et profiles, ainsi que
l'interface d'administration de Django.
"""

from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("lettings/", include("lettings.urls")),
    path("profiles/", include("profiles.urls")),
    path("admin/", admin.site.urls),
]
