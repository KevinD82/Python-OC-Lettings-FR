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

Ouvrir http://127.0.0.1:8000/. Pour utiliser l'image publiée :

.. code-block:: bash

   docker pull kevindelcroix/orange-county-lettings:latest

Reprendre la commande docker run avec cette image. Choisir un autre nom,
port et volume pour un deuxième conteneur.

Le script entrypoint.sh applique les migrations, charge les données si le
marqueur d'initialisation est absent, sécurise les comptes, collecte les fichiers
statiques et lance Gunicorn. Ne pas utiliser une base existante sans son
marqueur : les fixtures pourraient écraser des données. Ne pas supprimer le
volume si les données doivent être conservées.
