Guide d'utilisation
===================

Navigation
----------

Le site peut être ouvert en local à http://127.0.0.1:8000/ ou en ligne sur
https://orange-county-lettings-70so.onrender.com/.

Depuis l'accueil, choisir **Lettings** pour consulter les locations ou
**Profiles** pour consulter les profils.

Locations
---------

La rubrique Lettings présente les titres des locations enregistrées. Cliquer sur
un titre affiche le détail : numéro et rue, ville, État, code postal et code
pays. Les boutons de navigation permettent de revenir à la liste ou à l'accueil.

Profils
-------

La rubrique Profiles présente les noms d'utilisateurs. Cliquer sur un profil
affiche son prénom, son nom, son adresse e-mail et sa ville préférée. Ces pages
sont publiques : utiliser exclusivement des données fictives dans la
démonstration.

URL et routes
-------------

.. list-table::
   :header-rows: 1
   :widths: 40 31 29

   * - Chemin
     - Nom Django
     - Fonction
   * - ``/``
     - ``index``
     - Accueil
   * - ``/lettings/``
     - ``lettings:index``
     - Liste des locations
   * - ``/lettings/<letting_id>/``
     - ``lettings:letting``
     - Détail par identifiant entier
   * - ``/profiles/``
     - ``profiles:index``
     - Liste des profils
   * - ``/profiles/<username>/``
     - ``profiles:profile``
     - Détail par nom d'utilisateur
   * - ``/admin/``
     - Routes admin Django
     - Administration authentifiée

Une location ou un profil absent entraîne une réponse HTTP 404. Lorsque DEBUG
est désactivé, Django affiche les pages d'erreur personnalisées 404 et 500.

Administrer les données
-----------------------

Se connecter à /admin/ avec un compte habilité. L'administration Django donne
accès aux modèles Address, Letting et Profile ainsi qu'aux utilisateurs et groupes.
Elle permet, selon les permissions accordées, d'ajouter, modifier ou supprimer
des enregistrements.

Une location possède une adresse unique ; un profil est lié à un utilisateur
Django. La suppression d'une adresse ou d'un utilisateur peut entraîner celle
de l'enregistrement associé. Vérifier les conséquences avant de confirmer.

.. note::

   Les modifications effectuées sur l'instance Render gratuite ne sont pas
   durables (voir :doc:`limitations`). Aucun identifiant administrateur n'est
   fourni publiquement.
