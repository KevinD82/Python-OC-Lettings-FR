Surveillance et journalisation
==============================

Fonctionnement
--------------

La journalisation Python envoie les messages applicatifs vers la console avec
une date, un niveau, le nom du logger et le message. Les applications métier
sont configurées au niveau INFO ; le logger Django est au niveau WARNING.
Les logs sont visibles localement et dans les logs du service Render.

* INFO : demande normale d'une page.
* WARNING : situation anormale, notamment une location ou un profil absent.
* ERROR : exception inattendue ; logger.exception conserve la trace d'exécution.

Le SDK Sentry est initialisé dans oc_lettings_site/settings.py uniquement
lorsqu'un DSN est renseigné et SENTRY_ENABLED est True. Il utilise
DjangoIntegration et LoggingIntegration pour suivre les exceptions et intégrer
la journalisation. La disponibilité des événements et des logs dans Sentry
dépend aussi des paramètres du projet Sentry et de son offre.

Configuration
-------------

Créer ou sélectionner un projet Django sur https://sentry.io/, récupérer
son DSN depuis les paramètres et le renseigner dans l'environnement local,
ou dans les variables du service Render. Par exemple en local :

.. code-block:: text

   SENTRY_DSN=
   SENTRY_ENABLED=True
   SENTRY_ENVIRONMENT=development

Laisser le DSN vide désactive l'intégration. Utiliser
SENTRY_ENVIRONMENT=production sur Render et SENTRY_ENABLED=False pour les
tests automatisés. Ne pas publier de valeur réelle de DSN.

Diagnostic contrôlé
-------------------

Depuis un environnement autorisé avec Sentry configuré :

.. code-block:: console

   python manage.py shell -c "import sentry_sdk; sentry_sdk.capture_message('Test Sentry'); sentry_sdk.flush(timeout=5)"

Consulter les événements dans Issues, en vérifiant le projet et
l'environnement sélectionnés.

Pour tester les logs, ouvrir le shell Django et exécuter :

.. code-block:: console

   python manage.py shell

.. code-block:: python

   import logging
   import sentry_sdk

   logger = logging.getLogger("oc_lettings_site")
   logger.info("Test INFO")
   logger.warning("Test WARNING")
   logger.error("Test ERROR")
   sentry_sdk.flush(timeout=5)

Contrôler les logs console et, si la fonctionnalité est disponible et activée,
les logs et événements dans Sentry. Quitter le shell avec exit().

Le conteneur possède également un diagnostic au démarrage
(SENTRY_TEST_ON_STARTUP=True, valeur sensible à la casse dans le script).
Il capture un message de niveau error et affiche l'identifiant de l'événement
dans les logs. Laisser cette option à False en fonctionnement normal afin de
ne pas générer d'alertes artificielles. Voir :doc:`deploiement`.

Confidentialité
---------------

Le SDK est configuré avec data_collection={"user_info": False}. Les messages
applicatifs évitent de journaliser directement les noms d'utilisateurs et
mots de passe. Ils peuvent cependant contenir des identifiants de location ;
les traces et URL peuvent aussi inclure des informations personnelles.

Vérifier régulièrement les options de filtrage et de confidentialité dans
Sentry (scrubbers, adresses IP, champs sensibles). Ne pas transmettre de secrets
ni utiliser de données personnelles réelles dans cette démonstration.

Consulter la `documentation officielle Sentry <https://docs.sentry.io/>`_.
