
"""Configuration de l'administration de l'application profiles.

Ce module enregistre le modèle Profile dans l'interface
d'administration de Django afin de permettre la gestion
des profils utilisateurs.
"""

from django.contrib import admin

from .models import Profile


admin.site.register(Profile)
