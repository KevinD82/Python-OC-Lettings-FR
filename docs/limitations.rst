Limites et perspectives
=======================

Versions historiques
--------------------

Python 3.8.10 et Django 3.0 ont été conservés pour respecter le contexte
historique de l'application et limiter le périmètre de refactorisation.
Ces séries arrivent au-delà de leur période de maintenance : elles ne
reçoivent plus de correctifs de sécurité officiels.

L'application est donc destinée à une démonstration pédagogique, et non à un
service de production commerciale exposant de véritables utilisateurs.
Prévoir une migration progressive vers des versions maintenues, avec revue des
dépendances, tests de régression et mise à jour des images Docker.

Références : `versions Python <https://devguide.python.org/versions/>`_,
`versions Django <https://www.djangoproject.com/download/>`_.

Hébergement Render gratuit
--------------------------

Selon la documentation Render consultée le 18 décembre 2026 :

* Un service gratuit se met en veille après 15 minutes sans trafic et
  nécessite généralement environ une minute pour redémarrer.
* Le système de fichiers est éphémère : la base SQLite du conteneur et les
  données ajoutées seront perdues en cas de redéploiement, redémarrage ou
  mise en veille.
* Pas de disque persistant ni d'accès shell distant sur l'offre gratuite.
* Les ressources et quotas d'utilisation sont limités (notamment 750 heures
  d'instance gratuite par espace de travail et par mois).
* Les quotas de bande passante et de build peuvent également entraîner une
  suspension ou une facturation selon la configuration du compte.

Les fixtures et le script de démarrage recréent les données initiales mais
pas les modifications effectuées après leur chargement. Aucune garantie de
disponibilité ou de conservation des données utilisateur n'est apportée.

Les conditions peuvent évoluer ; vérifier la
`documentation Render Free <https://render.com/docs/free>`_ et les quotas
du compte avant tout changement d'offre.

Base de données et confidentialité
----------------------------------

SQLite suffit pour cette démonstration, mais présente des limites en cas
d'écritures simultanées et n'est pas durable avec le système de fichiers
gratuit de Render. Un service réel demanderait une base PostgreSQL persistante,
des sauvegardes testées et une stratégie de restauration.

Les profils, incluant des adresses e-mail, sont accessibles sans
authentification. Il faut donc limiter strictement la démonstration à des
données fictives. Pour un service réel, revoir les accès, la minimisation des
informations publiques et le filtrage des données envoyées à Sentry.

Incident de démarrage observé
-----------------------------

Un timeout Gunicorn isolé a été constaté lors d'un essai Docker local. Le
worker a été relancé automatiquement et le site répondait ensuite en HTTP 200.
La cause exacte n'a pas été établie ; aucun changement de configuration n'a
été appliqué pour ce seul incident. En cas de récurrence, examiner les traces,
la charge et les temps de réponse avant de modifier les délais du serveur.

Améliorations futures
---------------------

* Mettre Python, Django et les dépendances à niveau vers des versions maintenues.
* Remplacer SQLite par une base persistante adaptée à la charge.
* Réserver l'accès aux données de profils selon les permissions métier.
* Renforcer la supervision, les sauvegardes et les procédures de rollback.
* Ajuster la capacité d'hébergement aux besoins mesurés.
