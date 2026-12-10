"""Vues de l'application principale Orange County Lettings."""

from django.shortcuts import render


def index(request):
    """Affiche la page d'accueil du site.

    Paramètres :
        request (HttpRequest) : La requête HTTP reçue.

    Retour :
        HttpResponse : La réponse HTTP contenant la page d'accueil.
    """
    return render(request, 'index.html')
