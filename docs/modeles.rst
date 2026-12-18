Modèles de données et migrations
================================

Relations
---------

.. code-block:: text

   lettings.Address  (1) <------- (0..1) lettings.Letting
      id                                id
      number                            title
      street                            address_id (unique, FK)
      city
      state
      zip_code
      country_iso_code

   auth.User         (1) <------- (0..1) profiles.Profile
      id                                id
      username                          user_id (unique, FK)
      first_name                        favorite_city
      last_name
      email
      ...

Chaque location doit référencer une adresse ; une adresse peut être associée à
au plus une location. Chaque profil doit référencer un utilisateur Django ;
un utilisateur peut avoir au plus un profil. Les deux liens sont définis via
OneToOneField avec on_delete=models.CASCADE : supprimer l'adresse entraîne
la suppression de la location associée, supprimer l'utilisateur entraîne celle
du profil associé (pas l'inverse).

Address — Adresse
-----------------

Table : ``lettings_address``.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Champ
     - Type et validation
   * - number
     - Entier positif, maximum 9999.
   * - street
     - Texte, maximum 64 caractères.
   * - city
     - Texte, maximum 64 caractères.
   * - state
     - Texte, exactement 2 caractères.
   * - zip_code
     - Entier positif, maximum 99999.
   * - country_iso_code
     - Texte, exactement 3 caractères.

La représentation textuelle est le numéro suivi de la rue. Le code postal
étant stocké comme un entier, les éventuels zéros initiaux ne sont pas
préservés. Les validateurs Django s'exécutent lors de la validation des
modèles/formulaires ; ils ne sont pas tous des contraintes imposées par SQLite.

Letting — Location
------------------

Table : ``lettings_letting``.

* ``title`` : chaîne de 256 caractères au maximum.
* ``address`` : lien unique obligatoire vers Address.

La représentation textuelle retourne le titre.

Profile — Profil utilisateur
----------------------------

Table : ``profiles_profile``.

* ``user`` : lien unique obligatoire vers le modèle User de Django.
* ``favorite_city`` : chaîne de 64 caractères au maximum, facultative.

La représentation textuelle retourne le nom d'utilisateur. Les données de
compte demeurent dans ``auth_user``.

Migrations de refactorisation
-----------------------------

Les migrations initiales de lettings et profiles créent leurs nouvelles tables.
Ensuite, les migrations ``0002_copy_legacy_data.py`` recopient les anciens
objets d'oc_lettings_site en conservant les identifiants, les champs et les
relations. La migration ``oc_lettings_site/0002_auto_20261207_1920.py``
supprime les anciens modèles après les migrations de copie, grâce à leurs
dépendances. Les migrations suivantes ajustent les métadonnées des modèles.

Une base contenant des données doit être sauvegardée avant toute migration.
Les migrations de copie n'ont pas de fonction inverse ; un retour arrière
de cette refactorisation nécessite une stratégie de restauration de la base.

Les fixtures JSON sont destinées à recréer les données initiales sur une base
vide, notamment au démarrage d'un nouveau conteneur. Elles ne constituent
pas une sauvegarde des données ajoutées après le premier démarrage.

Commandes utiles
----------------

.. code-block:: console

   python manage.py showmigrations
   python manage.py makemigrations --check --dry-run

Pour examiner la base locale (SQLite CLI nécessaire) :

.. code-block:: console

   sqlite3 oc-lettings-site.sqlite3

.. code-block:: sql

   .tables
   PRAGMA table_info(profiles_profile);
   SELECT user_id, favorite_city
   FROM profiles_profile
   WHERE favorite_city LIKE 'B%';
   .quit

Adapter le chemin de la base si DJANGO_DB_PATH a été configuré.
