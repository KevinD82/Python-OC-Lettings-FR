#!/usr/bin/env python
"""Point d'entrée des commandes d'administration du projet Django."""

import os
import sys


def main():
    """Exécute les commandes d'administration de Django.

    Configure le module de paramètres du projet et transmet
    les arguments de la ligne de commande à Django.

    Exceptions :
        ImportError : Si Django ne peut pas être importé.
    """
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "oc_lettings_site.settings")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
