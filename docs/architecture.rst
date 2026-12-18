Architecture technique
======================

Séparation des responsabilités
------------------------------

Le projet adopte l'architecture Models-Templates-Views de Django. Les modèles
définissent les données, les vues traitent les requêtes et les templates
produisent les pages HTML. Le routage URL relie les requêtes aux vues.

.. code-block:: text

   Python-OC-Lettings-FR/
   |-- oc_lettings_site/     Configuration, accueil et commandes
   |-- lettings/            Adresses et locations
   |-- profiles/            Profils utilisateurs
   |-- templates/           Base et pages communes (404, 500)
   |-- static/              Ressources CSS, JS, images et polices
   |-- fixtures/            Données de démonstration
   |-- docs/                Documentation Sphinx
   |-- .github/workflows/   Pipeline d'intégration et de déploiement
   |-- manage.py            Commandes de gestion Django
   |-- Dockerfile           Construction de l'image
   `-- entrypoint.sh        Initialisation du conteneur

Chaque application métier dispose de ses propres modèles, vues, URL, templates,
migrations, tests et configuration d'administration. L'application
``oc_lettings_site`` conserve la configuration centrale et la vue d'accueil.
Les anciens modèles ont été retirés après transfert des données dans les
applications métier.

Cycle d'une requête
-------------------

.. code-block:: text

   Navigateur HTTP(S)
          |
          v
   URLs du projet (oc_lettings_site/urls.py)
          |
          v
   URLs de lettings ou profiles
          |
          v
   Vue Django ---- ORM ---- SQLite
          |
          v
   Template HTML + contexte
          |
          v
   Réponse HTTP au navigateur

Par exemple, la route ``/lettings/<letting_id>/`` appelle la vue
``lettings.views.letting``. Celle-ci charge la location par son identifiant
avec get_object_or_404, prépare le titre et l'adresse puis rend
``lettings/letting.html``. Si la location n'existe pas, Django retourne une
404.

Les espaces de noms ``lettings`` et ``profiles`` évitent les conflits de
noms d'URL. Les templates utilisent ces noms (par exemple
``lettings:index``) plutôt que des URLs codées à la main.

Fichiers et composants
----------------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Composant
     - Responsabilité
   * - ``oc_lettings_site/settings.py``
     - Applications, base SQLite, templates, variables d'environnement,
       sécurité, fichiers statiques et Sentry.
   * - ``lettings/models.py``
     - Modèles Address et Letting.
   * - ``profiles/models.py``
     - Modèle Profile lié à User.
   * - ``lettings/views.py`` et ``profiles/views.py``
     - Affichage des listes et détails, journalisation et gestion des erreurs.
   * - ``templates/base.html``
     - Structure commune des pages.
   * - ``lettings/admin.py`` et ``profiles/admin.py``
     - Enregistrement des modèles dans l'administration Django.
   * - ``oc_lettings_site/wsgi.py``
     - Point d'entrée de Gunicorn en déploiement.

WhiteNoise est installé après SecurityMiddleware. Les ressources sont copiées
dans staticfiles/ par collectstatic et servies par WhiteNoise sans serveur
statique séparé.

Gestion des erreurs
-------------------

Les vues métier journalisent les demandes ordinaires, distinguent les ressources
absentes des exceptions inattendues, puis propagent ces exceptions à Django.
Cette approche préserve les codes HTTP appropriés. Les templates 404.html
et 500.html affichent des pages d'erreur lorsque DEBUG=False. La configuration
Sentry est détaillée dans :doc:`sentry`.
