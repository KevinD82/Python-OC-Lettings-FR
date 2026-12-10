"""Modèles de données des adresses et des biens immobiliers en location."""

from django.core.validators import MaxValueValidator, MinLengthValidator
from django.db import models


class Address(models.Model):
    """Représente l'adresse postale d'un bien immobilier."""

    number = models.PositiveIntegerField(validators=[MaxValueValidator(9999)])
    street = models.CharField(max_length=64)
    city = models.CharField(max_length=64)
    state = models.CharField(max_length=2, validators=[MinLengthValidator(2)])
    zip_code = models.PositiveIntegerField(validators=[MaxValueValidator(99999)])
    country_iso_code = models.CharField(
        max_length=3, validators=[MinLengthValidator(3)]
    )

    class Meta:
        """Configure les métadonnées du modèle Address."""

        verbose_name_plural = "Addresses"

    def __str__(self):
        """Retourne le numéro et le nom de la rue.

        Retour :
            str : La représentation textuelle de l'adresse.
        """
        return f"{self.number} {self.street}"


class Letting(models.Model):
    """Représente un bien immobilier en location associé à une adresse."""

    title = models.CharField(max_length=256)
    address = models.OneToOneField(Address, on_delete=models.CASCADE)

    def __str__(self):
        """Retourne le titre du bien immobilier.

        Retour :
            str : Le titre de la location.
        """
        return self.title
