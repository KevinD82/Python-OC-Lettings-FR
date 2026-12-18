Modèles de données
==================

* Address : numéro, rue, ville, État, code postal et code pays.
* Letting : titre et adresse de la location.
* Profile : utilisateur Django et ville préférée.
* User : modèle Django qui contient les informations du compte.

Letting est lié à Address et Profile à User par des relations OneToOneField.
Supprimer une adresse supprime la location liée ; supprimer un utilisateur
supprime son profil. L'inverse n'est pas automatique.

Lors de la séparation des applications, les migrations
``0002_copy_legacy_data.py`` ont transféré les anciennes données avec leurs
identifiants avant la suppression des anciennes tables. Ces migrations de copie
ne sont pas réversibles : conserver une sauvegarde de la base.
