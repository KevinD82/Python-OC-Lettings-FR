"""Modèle de données des profils utilisateurs."""

from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """Représente le profil d'un utilisateur du site.

    Chaque profil est associé à un utilisateur Django unique
    et permet de renseigner sa ville préférée.
    """

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    favorite_city = models.CharField(max_length=64, blank=True)

    def __str__(self):
        """Retourne le nom d'utilisateur associé au profil.

        Retour :
            str : Le nom d'utilisateur.
        """
        return self.user.username
