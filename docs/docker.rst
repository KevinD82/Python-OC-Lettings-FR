Docker et exécution en conteneur
================================

Principe
--------

Docker empaquette l'application et ses dépendances dans une image à partir du
Dockerfile. Le conteneur exécute cette image dans un environnement isolé.

L'image part de python:3.8.10-slim, installe requirements.txt, copie le code
source et exécute Gunicorn avec un utilisateur non privilégié (appuser).
Le fichier .dockerignore exclut notamment les fichiers .env, la base SQLite
locale, le venv et le dépôt Git. La base du conteneur est distincte de celle du
poste de développement.

Construire et exécuter
----------------------

Prérequis : Docker Desktop (Windows/macOS) ou Docker Engine (Linux) démarré.

Depuis la racine du dépôt :

.. code-block:: console

   docker build -t orange-county-lettings:local .

Créer une configuration .env.docker depuis .env.example (sans écraser un
fichier existant). Dans PowerShell :

.. code-block:: powershell

   Copy-Item .env.example .env.docker

Dans Bash :

.. code-block:: bash

   cp .env.example .env.docker

Renseigner DJANGO_SECRET_KEY avec une clé générée pour ce conteneur et
DJANGO_ADMIN_PASSWORD avec un mot de passe fort respectant les validateurs
Django. Pour le test local, utiliser DJANGO_DEBUG=False,
DJANGO_SECURE_MODE=False, DJANGO_TRUST_PROXY=False,
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1 et SENTRY_ENABLED=False. Laisser
le chemin de base par défaut du Dockerfile.

.. code-block:: console

   docker volume create oc-lettings-data
   docker run --name oc-lettings-local -p 127.0.0.1:8000:8000 --env-file .env.docker -v oc-lettings-data:/app/data orange-county-lettings:local

Ouvrir http://127.0.0.1:8000/. Pour libérer le port si un autre serveur tourne
déjà, utiliser par exemple -p 127.0.0.1:8001:8000.

Le volume nommé conserve la base et son marqueur d'initialisation entre les
recréations du conteneur. Ne pas supprimer le volume si les données qu'il
contient doivent être conservées.

Image publiée
-------------

La même application est disponible dans le registre Docker Hub :

.. code-block:: console

   docker pull kevindelcroix/orange-county-lettings:latest

Pour tester cette image, utiliser la commande docker run précédente en
remplaçant le nom de l'image par kevindelcroix/orange-county-lettings:latest
et en choisissant un nom de conteneur et, si nécessaire, un port et volume
distincts. Pour reproduire une version précise, utiliser l'étiquette du commit
Git à la place de latest.

Initialisation du conteneur
---------------------------

Le script entrypoint.sh réalise les opérations suivantes :

#. Appliquer les migrations Django.
#. Importer les trois fixtures (utilisateurs, locations/adresses, profils)
   seulement en l'absence du fichier de marqueur associé à la base.
#. Sécuriser les comptes de démonstration ; le mot de passe admin est fourni
   par DJANGO_ADMIN_PASSWORD, et les anciens mots de passe des quatre comptes
   de démonstration sont rendus inutilisables.
#. Créer le marqueur d'initialisation lorsque le premier chargement réussit.
#. Collecter les fichiers statiques avec collectstatic.
#. Envoyer éventuellement le diagnostic Sentry si demandé.
#. Lancer Gunicorn sur 0.0.0.0 et le port PORT (8000 à défaut).

La commande secure_demo_accounts est également exécutée aux démarrages
suivants pour maintenir les comptes concernés sécurisés. Elle échoue si le
mot de passe admin manque ou est invalide. Ne pas utiliser un chemin de base
contenant des données existantes sans son marqueur : les fixtures risquent
d'écraser des données portant les mêmes identifiants.

Commandes de maintenance
------------------------

.. code-block:: console

   docker ps -a
   docker logs oc-lettings-local
   docker stop oc-lettings-local
   docker start oc-lettings-local

Pour supprimer uniquement le conteneur arrêté, utiliser
``docker rm oc-lettings-local``. Le volume nommé reste présent. Les
modifications de configuration de .env.docker nécessitent la recréation du
conteneur pour être prises en compte.

Voir la `documentation Docker <https://docs.docker.com/>`_.
