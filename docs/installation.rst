Installation locale
===================

Installer Git et Python 3.8.10, puis ouvrir un terminal.

.. code-block:: bash

   git clone https://github.com/KevinD82/Python-OC-Lettings-FR.git
   cd Python-OC-Lettings-FR
   python -m venv venv

Sous Windows (PowerShell) :

.. code-block:: powershell

   .\venv\Scripts\Activate.ps1

Sous Linux ou macOS : ``source venv/bin/activate``.

.. code-block:: bash

   python -m pip install -r requirements.txt

Configuration
-------------

Copier le fichier .env.example dans .env sans écraser un fichier existant.
Générer une clé secrète :

.. code-block:: bash

   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

Renseigner DJANGO_SECRET_KEY avec cette clé. Pour travailler en local :

.. code-block:: text

   DJANGO_DEBUG=True
   DJANGO_SECURE_MODE=False
   DJANGO_TRUST_PROXY=False
   DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
   SENTRY_ENABLED=False

Ne jamais publier le fichier .env, les clés ou les mots de passe.

Démarrage
---------

Sauvegarder la base SQLite existante avant toute migration.

.. code-block:: bash

   python manage.py migrate
   python manage.py check
   python manage.py runserver

Ouvrir http://127.0.0.1:8000/. Pour arrêter le serveur, faire Ctrl+C.

Sur une base vide uniquement, on peut charger les données de démonstration :

.. code-block:: bash

   python manage.py loaddata fixtures/users.json fixtures/lettings.json fixtures/profiles.json

Définir DJANGO_ADMIN_PASSWORD avec un mot de passe fort, puis lancer
``python manage.py secure_demo_accounts`` pour sécuriser les comptes de
démonstration. Ne pas recharger les fixtures sur une base contenant des données.

Pour créer un nouvel administrateur, utiliser
``python manage.py createsuperuser``. Si admin existe déjà, utiliser
``python manage.py changepassword admin``.
