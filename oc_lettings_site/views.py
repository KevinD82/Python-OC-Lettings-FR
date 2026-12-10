"""Vues de l'application principale Orange County Lettings."""

import logging

from django.shortcuts import render

logger = logging.getLogger(__name__)


def index(request):
    """Affiche la page d'accueil du site.

    Paramètres :
        request (HttpRequest) : La requête HTTP reçue.

    Retour :
        HttpResponse : La réponse HTTP contenant la page d'accueil.
    """
    logger.info("Home page requested")
    return render(request, "index.html")
