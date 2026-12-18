Tests
=====

Pytest vérifie le fonctionnement des pages, des modèles et des erreurs.
Flake8 vérifie le respect des règles de style Python.

Depuis le dossier du projet, avec le venv activé :

.. code-block:: bash

   python manage.py check
   python manage.py makemigrations --check --dry-run
   python -m flake8
   python -m pytest --cov=. --cov-report=term-missing --cov-fail-under=81

La couverture mesure la part du code exécutée par les tests. Le minimum
demandé par le pipeline est de 81 %. Sentry est désactivé pendant les tests.
