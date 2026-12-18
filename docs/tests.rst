Tests et qualité du code
========================

Outils et exécution
-------------------

Depuis la racine du dépôt, dans l'environnement virtuel de l'application,
avec DJANGO_SECRET_KEY défini :

.. code-block:: console

   python manage.py check
   python manage.py makemigrations --check --dry-run
   python -m flake8
   python -m pytest

Pytest et pytest-django exécutent les tests unitaires et d'intégration. Le client
de test Django simule les requêtes HTTP ; les fixtures de test créent des
objets isolés et les tests nécessitant la base sont marqués django_db.

Couverture du code
------------------

Pour mesurer les lignes exécutées par les tests avec le même seuil que la CI :

.. code-block:: console

   python -m pytest --cov=. --cov-report=term-missing --cov-fail-under=81

Pour générer un rapport HTML consultable dans un navigateur :

.. code-block:: console

   python -m pytest --cov=. --cov-report=html

Ouvrir ``htmlcov/index.html``. Les fichiers générés ne sont pas à versionner.
Le seuil de 81 % est imposé par le pipeline ; il s'agit d'une mesure de
couverture des instructions, pas d'une garantie d'absence de défauts.

Périmètre des tests
-------------------

.. list-table::
   :header-rows: 1
   :widths: 39 61

   * - Fichier
     - Comportements vérifiés
   * - ``lettings/tests.py``
     - Représentations textuelles, liste/détail, contextes des templates,
       réponse 404 et journalisation des exceptions 500.
   * - ``profiles/tests.py``
     - Représentation du profil et lien utilisateur, listes/détails,
       réponses 404/500 et journalisation.
   * - ``oc_lettings_site/tests.py``
     - Accueil, pages 404/500 personnalisées, désactivation de Sentry.
   * - ``oc_lettings_site/test_secure_demo_accounts.py``
     - Sécurisation des comptes de démonstration et du mot de passe admin.

Le fichier setup.cfg centralise les paramètres Flake8 (longueur maximale de
99 caractères, migrations et venv exclus), Pytest (module settings, fichiers
tests.py et test_*.py, plugin pytest_config) et Coverage.py (applications
métier, exclusion des migrations, tests et points d'entrée WSGI/ASGI).

Le plugin ``pytest_config.py`` fixe SENTRY_ENABLED=False avant
l'initialisation Django. Les tests ne doivent pas polluer les événements
de production.

Vérifications manuelles
-----------------------

Après livraison d'une nouvelle version, ouvrir l'accueil, les listes et les
pages de détail ; contrôler l'affichage des ressources statiques, l'interface
admin, une URL inexistante et, sur Render, le HTTPS. Effectuer un diagnostic
Sentry contrôlé si nécessaire, sans provoquer de panne sur le site public.
