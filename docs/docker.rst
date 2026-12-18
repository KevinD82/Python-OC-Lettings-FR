Docker
======

Docker permet de lancer l'application avec ses dépendances.
Démarrer Docker Desktop puis construire l'image :

.. code-block:: bash

   docker build -t orange-county-lettings:local .

Copier .env.example dans .env.docker sans écraser un fichier existant.
Renseigner une clé Django et un mot de passe admin forts, propres au conteneur.
Pour un test local, utiliser :

.. code-block:: text

   DJANGO_DEBUG=False
   DJANGO_SECURE_MODE=False
   DJANGO_TRUST_PROXY=False
   DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
   SENTRY_ENABLED=False

Conserver le chemin de base prévu dans le Dockerfile.

.. code-block:: bash

   docker volume create oc-lettings-data
   docker run --name oc-lettings-local -p 127.0.0.1:8000:8000 --env-file .env.docker -v oc-lettings-data:/app/data orange-county-lettings:local

Ouvrir http://127.0.0.1:8000/.

Utiliser l'image Docker Hub
---------------------------

Pour récupérer l'image publiée et lancer le site en une seule commande :

.. code-block:: bash

   docker run --pull always --rm --name oc-lettings-demo -p 127.0.0.1:8001:8000 --env-file .env.docker kevindelcroix/orange-county-lettings:latest

Ouvrir http://127.0.0.1:8001/.

Pour arrêter le conteneur, utiliser Ctrl+C.
Les modifications des données de ce conteneur de test ne sont pas conservées.

Le script entrypoint.sh applique les migrations, charge les données si le
marqueur d'initialisation est absent, sécurise les comptes, collecte les fichiers
statiques et lance Gunicorn. Ne pas utiliser une base existante sans son
marqueur : les fixtures pourraient écraser des données. Ne pas supprimer le
volume si les données doivent être conservées.
