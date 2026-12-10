"""Configuration de l'administration de l'application lettings.

Ce module enregistre les modèles Address et Letting dans
l'interface d'administration de Django afin de permettre
la gestion des adresses et des biens immobiliers en location.
"""

from django.contrib import admin

from .models import Address, Letting

admin.site.register(Address)
admin.site.register(Letting)
