"""Vues de l'application de gestion des biens immobiliers en location."""

import logging

from django.http import Http404
from django.shortcuts import get_object_or_404, render

from .models import Letting

logger = logging.getLogger(__name__)


def index(request):
    """Affiche la liste de tous les biens immobiliers en location.

    Paramètres :
        request (HttpRequest) : La requête HTTP reçue.

    Retour :
        HttpResponse : La page contenant la liste des locations.
    """
    logger.info("Lettings list requested")

    try:
        lettings_list = Letting.objects.all()
        context = {"lettings_list": lettings_list}

        return render(request, "lettings/index.html", context)

    except Exception:
        logger.exception("Error while displaying the lettings list")
        raise


def letting(request, letting_id):
    """Affiche les informations détaillées d'un bien immobilier.

    Paramètres :
        request (HttpRequest) : La requête HTTP reçue.
        letting_id (int) : L'identifiant unique de la location.

    Retour :
        HttpResponse : La page contenant le titre et l'adresse du bien.

    Exceptions :
        Http404 : Si la location demandée n'existe pas.
    """
    logger.info("Letting details requested: ID=%s", letting_id)

    try:
        letting = get_object_or_404(Letting, id=letting_id)
        context = {"title": letting.title, "address": letting.address}

        return render(request, "lettings/letting.html", context)

    except Http404:
        logger.warning("Letting not found: ID=%s", letting_id)
        raise

    except Exception:
        logger.exception("Error while displaying letting: ID=%s", letting_id)
        raise
