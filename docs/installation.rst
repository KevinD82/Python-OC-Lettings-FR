Installation locale
===================

Prérequis
---------

* Git et Python 3.8.10, avec pip et le module venv.
* Un terminal PowerShell (Windows) ou Bash (Linux/macOS).
* Un navigateur web.
* SQLite CLI (facultatif).
* Un compte Sentry seulement si la surveillance distante est souhaitée.

Clonage et environnement virtuel
--------------------------------

Exécuter les commandes depuis le répertoire choisi pour le projet :

.. code-block:: console

   git clone https://github.com/KevinD82/Python-OC-Lettings-FR.git
   cd Python-OC-Lettings-FR
   python --version
   python -m venv venv

Sous Windows, activer l'environnement dans PowerShell :

.. code-block:: powershell

   .\venv\Scripts\Activate.ps1

Sous Linux ou macOS :

.. code-block:: bash

   source venv/bin/activate

Vérifier que Python correspond à la version attendue, puis installer les
dépendances :

.. code-block:: console

   python --version
   python -m pip install -r requirements.txt
   python -m pip check

Configuration
-------------

Créer le fichier local ``.env`` à partir de ``.env.example`` s'il n'existe
pas déjà. Ne pas écraser une configuration en cours d'utilisation.

Windows :

.. code-block:: powershell

   Copy-Item .env.example .env

Linux/macOS :

.. code-block:: bash

   cp .env.example .env

Générer une clé secrète propre à l'environnement :

.. code-block:: console

   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

Renseigner la clé obtenue dans ``DJANGO_SECRET_KEY`` du fichier ``.env``.
Pour une exécution locale en HTTP, conserver ``DJANGO_DEBUG=True`` et
``DJANGO_SECURE_MODE=False``. Sans compte Sentry, laisser le DSN vide ou
définir ``SENTRY_ENABLED=False``.

.. list-table:: Variables d'environnement
   :header-rows: 1
   :widths: 40 60

   * - Variable
     - Rôle et valeur par défaut si applicable
   * - ``DJANGO_SECRET_KEY``
     - Obligatoire. Clé propre à chaque environnement, jamais versionnée.
   * - ``DJANGO_DEBUG``
     - Mode débogage. Par défaut False dans le code ; True dans l'exemple local.
   * - ``DJANGO_ALLOWED_HOSTS``
     - Hôtes séparés par des virgules ; localhost,127.0.0.1 par défaut.
   * - ``DJANGO_SECURE_MODE``
     - Redirection HTTPS, cookies sécurisés et HSTS (False par défaut).
   * - ``DJANGO_TRUST_PROXY``
     - Reconnaît le HTTPS transmis par un proxy de confiance (False par défaut).
   * - ``DJANGO_DB_PATH``
     - Chemin SQLite ; à défaut, oc-lettings-site.sqlite3 à la racine.
   * - ``SENTRY_DSN``
     - DSN du projet Sentry ; si absent, aucune initialisation du SDK.
   * - ``SENTRY_ENABLED``
     - Active Sentry si le DSN est renseigné (True par défaut).
   * - ``SENTRY_ENVIRONMENT``
     - Nom de l'environnement Sentry (development par défaut).
   * - ``SENTRY_TEST_ON_STARTUP``
     - Diagnostic facultatif du conteneur (False par défaut).
   * - ``DJANGO_ADMIN_PASSWORD``
     - Obligatoire pour la commande secure_demo_accounts et le conteneur.
   * - ``PORT``
     - Port Gunicorn fourni par l'hébergeur (8000 par défaut).

.. warning::

   Le fichier .env est privé. Ne jamais le committer, communiquer sa clé
   secrète, son mot de passe administrateur ou le DSN réel. En production,
   utiliser des valeurs distinctes et un environnement configuré par l'hébergeur.

Base et démarrage
-----------------

Le dépôt contient une base SQLite historique. Avant de migrer une base existante,
arrêter le serveur et faire une copie de sauvegarde hors du dépôt. Les migrations
de transfert de données sont expliquées dans :doc:`modeles`.

.. code-block:: console

   python manage.py migrate
   python manage.py check
   python manage.py runserver

Ouvrir http://127.0.0.1:8000/ dans le navigateur. Arrêter le serveur avec
Ctrl+C. Pour changer le port local : ``python manage.py runserver 8001``.

Sur une nouvelle base vide uniquement, il est possible d'importer les fixtures
de démonstration après les migrations :

.. code-block:: console

   python manage.py loaddata fixtures/users.json fixtures/lettings.json fixtures/profiles.json

Ne pas exécuter cette importation sur une base contenant des données à conserver :
les fixtures utilisent des identifiants prédéfinis. Définir un mot de passe
administrateur fort dans l'environnement avant de lancer
``python manage.py secure_demo_accounts``. Voir :doc:`docker` pour
l'initialisation automatisée. Si les données sont déjà présentes, ne pas les
réimporter.

Pour créer un administrateur local si nécessaire :

.. code-block:: console

   python manage.py createsuperuser

Si le compte admin existe déjà, utiliser ``python manage.py changepassword admin``.
Ne pas reprendre d'anciens identifiants de démonstration.

Dépannage
---------

* Module introuvable : vérifier l'activation du venv et les dépendances.
* Erreur DJANGO_SECRET_KEY : renseigner la clé dans le .env.
* DisallowedHost : autoriser le nom d'hôte réellement utilisé.
* Boucle HTTPS en local : vérifier que DJANGO_SECURE_MODE est False.
* Port occupé : choisir un autre port.

Les commandes de vérification figurent dans :doc:`tests`.
