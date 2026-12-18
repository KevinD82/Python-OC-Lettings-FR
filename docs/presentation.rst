Présentation du projet
======================

Contexte et objectifs
---------------------

Orange County Lettings est un site de démonstration conçu à partir d'une
application existante. Le projet consiste à réduire sa dette technique, séparer
ses fonctionnalités en applications Django, préserver les données, tester les
comportements et mettre en place une chaîne de livraison automatisée.

Fonctionnalités
---------------

* Accueil et navigation entre les deux rubriques.
* Liste et détail des biens en location (titre et adresse).
* Liste et détail des profils (nom d'utilisateur, coordonnées de démonstration
  et ville préférée).
* Administration Django, accessible après authentification, pour gérer les
  données et les comptes.
* Pages personnalisées pour les erreurs HTTP 404 et 500.

Le site public est un catalogue en lecture seule : il ne propose ni réservation,
ni paiement, ni création de compte en libre-service.

Technologies principales
------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Technologie
     - Rôle
   * - Python 3.8.10 et Django 3.0
     - Langage et framework web historiques conservés pour ce projet.
   * - SQLite
     - Stockage relationnel local.
   * - HTML / CSS / templates Django
     - Présentation des pages.
   * - Gunicorn et WhiteNoise
     - Serveur WSGI et distribution des fichiers statiques en déploiement.
   * - Pytest, Coverage.py et Flake8
     - Tests, mesure de couverture et contrôle du style.
   * - Sentry et logging
     - Surveillance des erreurs et journalisation.
   * - Docker, Docker Hub, GitHub Actions et Render
     - Empaquetage, publication et livraison automatisée.
   * - Sphinx et Read the Docs
     - Génération et hébergement de cette documentation.

Les versions historiques évitent de mélanger la refactorisation avec une
migration de framework. Elles ne sont plus maintenues ; voir :doc:`limitations`.
