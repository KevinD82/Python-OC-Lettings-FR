"""Configuration des URL de l'application profiles.

Ce module définit les routes permettant d'accéder
à la liste des profils et au détail d'un profil
à partir du nom d'utilisateur.
"""

from django.urls import path

from . import views


app_name = "profiles"

urlpatterns = [
    path("", views.index, name="index"),
    path("<str:username>/", views.profile, name="profile"),
]
