Construire et publier cette documentation
=========================================

Génération locale
-----------------

Le dossier docs/ contient des fichiers reStructuredText (.rst) et la
configuration Sphinx (conf.py). Le thème Read the Docs organise les pages
et la navigation. Sphinx 7.1.2 est choisi pour rester compatible avec
Python 3.8 ; Sphinx a abandonné cette version de Python à partir de la
série 7.2.

Les dépendances documentaires sont séparées de requirements.txt pour ne pas
alourdir l'image de l'application. La documentation ne charge ni les
settings Django, ni la base de données, ni les secrets de production.
Un environnement virtuel dédié à la documentation peut donc être utilisé.

Dans le dossier racine du dépôt, depuis un environnement Python activé :

.. code-block:: console

   python -m pip install -r docs/requirements.txt
   python -m sphinx -W --keep-going -b html docs docs/_build/html

L'option -W considère les avertissements comme des erreurs.
Ouvrir docs/_build/html/index.html dans un navigateur. Les fichiers générés
sont exclus du versionnement.

Publication sur Read the Docs
-----------------------------

La configuration .readthedocs.yaml à la racine du dépôt indique le système
de build Ubuntu, Python 3.12 (indépendant du runtime Django), le chemin
docs/conf.py, les dépendances et la règle d'échec en cas d'avertissement.

Dans Read the Docs Community :

#. Se connecter via GitHub avec les autorisations nécessaires sur ce dépôt.
#. Importer KevinD82/Python-OC-Lettings-FR comme projet de documentation.
#. Choisir master comme branche principale après la validation de la
   documentation et lancer une génération.
#. Vérifier que le build latest est réussi et que chaque page est lisible
   depuis le site documentaire public.
#. Reporter l'adresse publique réellement attribuée par Read the Docs
   dans le README.

La configuration ne requiert ni la clé secrète Django, ni les variables Render,
ni un compte Sentry sur Read the Docs. Vérifier les builds après chaque
mise à jour de la documentation.

Ressources :
`Sphinx <https://www.sphinx-doc.org/>`_,
`Read the Docs <https://docs.readthedocs.com/platform/latest/intro/sphinx.html>`_.
