Structure du projet
===================

Le code est divisé en trois parties :

* oc_lettings_site : configuration Django et page d'accueil.
* lettings : gestion des locations et adresses.
* profiles : gestion des profils utilisateurs.

Chaque application possède ses propres modèles, vues, URL et migrations.
Les URL appellent les vues, qui récupèrent les données et les affichent dans
les templates HTML. La base de données utilisée est SQLite.

.. toctree::
   :maxdepth: 1

   modeles
