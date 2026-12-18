Générer la documentation
========================

Les pages sont écrites dans les fichiers .rst du dossier docs. Sphinx les
transforme en pages HTML. Dans un venv séparé :

.. code-block:: bash

   python -m pip install -r docs/requirements.txt
   python -m sphinx -W --keep-going -b html docs docs/_build/html

Ouvrir docs/_build/html/index.html dans le navigateur.

Read the Docs utilise le fichier .readthedocs.yaml pour générer la
documentation en ligne après une mise à jour de la branche master :

https://orange-county-lettings-kevind82.readthedocs.io/fr/latest/
