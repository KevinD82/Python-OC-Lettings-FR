"""Configuration WSGI du projet Orange County Lettings.

Ce module fournit le point d'entrée de l'application Django
pour les serveurs compatibles avec le protocole WSGI,
permettant le traitement synchrone des requêtes HTTP.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "oc_lettings_site.settings")

application = get_wsgi_application()
