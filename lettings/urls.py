"""Configuration des URL de l'application lettings.

Ce module définit les routes permettant d'accéder
à la liste des locations et au détail d'une location
à partir de son identifiant.
"""

from django.urls import path

from . import views

app_name = "lettings"

urlpatterns = [
    path("", views.index, name="index"),
    path("<int:letting_id>/", views.letting, name="letting"),
]
