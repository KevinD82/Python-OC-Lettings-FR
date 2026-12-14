"""Sécurisation des comptes de démonstration avant le déploiement."""

import os

from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction


class Command(BaseCommand):
    """Sécurise les comptes utilisateurs issus de la base de démonstration."""

    help = "Sécurise les comptes de démonstration."

    @transaction.atomic
    def handle(self, *args, **options):
        """Neutralise les anciens mots de passe et sécurise le compte admin."""

        admin_password = os.getenv("DJANGO_ADMIN_PASSWORD")

        if not admin_password:
            raise CommandError("La variable DJANGO_ADMIN_PASSWORD est obligatoire.")

        try:
            admin = User.objects.get(username="admin")
        except User.DoesNotExist:
            raise CommandError("Le compte administrateur est introuvable.")
        try:
            validate_password(admin_password, user=admin)
        except ValidationError:
            raise CommandError(
                "Le mot de passe administrateur ne respecte pas "
                "les exigences de sécurité."
            )

        demo_usernames = [
            "4meRomance",
            "AirWow",
            "DavWin",
            "HeadlinesGazer",
        ]

        demo_users = User.objects.filter(username__in=demo_usernames)

        for user in demo_users:
            if user.has_usable_password():
                user.set_unusable_password()
                user.save(update_fields=["password"])

        if not admin.check_password(admin_password):
            admin.set_password(admin_password)
            admin.save(update_fields=["password"])

        self.stdout.write(self.style.SUCCESS("Comptes de démonstration sécurisés."))
