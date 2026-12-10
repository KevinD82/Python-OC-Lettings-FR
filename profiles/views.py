"""Vues de l'application de gestion des profils utilisateurs."""

from django.shortcuts import get_object_or_404, render

from .models import Profile


def index(request):
    """Affiche la liste de tous les profils utilisateurs.

    Paramètres :
        request (HttpRequest) : La requête HTTP reçue.

    Retour :
        HttpResponse : La page contenant la liste des profils.
    """
    profiles_list = Profile.objects.all()
    context = {"profiles_list": profiles_list}

    return render(request, "profiles/index.html", context)


def profile(request, username):
    """Affiche les informations détaillées d'un profil utilisateur.

    Paramètres :
        request (HttpRequest) : La requête HTTP reçue.
        username (str) : Le nom d'utilisateur recherché.

    Retour :
        HttpResponse : La page contenant les informations du profil.

    Exceptions :
        Http404 : Si le profil demandé n'existe pas.
    """
    profile = get_object_or_404(Profile, user__username=username)
    context = {"profile": profile}

    return render(request, "profiles/profile.html", context)
