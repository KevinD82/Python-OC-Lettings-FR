"""Configuration ASGI du projet Orange County Lettings.

Ce module fournit le point d'entrée de l'application Django
pour les serveurs compatibles avec le protocole ASGI,
permettant notamment la gestion des requêtes asynchrones.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "oc_lettings_site.settings")

application = get_asgi_application()
