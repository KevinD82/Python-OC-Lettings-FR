Structure du projet
===================

Le code est divisé en trois parties :

* oc_lettings_site : configuration Django et page d'accueil.
* lettings : gestion des locations et adresses.
* profiles : gestion des profils utilisateurs.

Chaque application possède ses propres modèles, vues, URL et migrations.
Les URL appellent les vues, qui récupèrent les données et les affichent dans
les templates HTML. La base de données utilisée est SQLite.

Routes HTTP
-----------

L'application ne possède pas d'API REST.
Les principales URL du site sont :

* ``/`` : page d'accueil.
* ``/lettings/`` : liste des locations.
* ``/lettings/<id>/`` : détail d'une location.
* ``/profiles/`` : liste des profils.
* ``/profiles/<username>/`` : détail d'un profil.
* ``/admin/`` : interface d'administration.


.. toctree::
   :maxdepth: 1

   modeles
