Sentry et logs
==============

Sentry permet de retrouver les erreurs de l'application. Les logs sont aussi
visibles dans le terminal et sur Render :

* INFO : fonctionnement normal.
* WARNING : problème, par exemple un profil introuvable.
* ERROR : erreur inattendue.

Pour activer Sentry, renseigner SENTRY_DSN avec le DSN du projet Sentry,
SENTRY_ENABLED=True et SENTRY_ENVIRONMENT (development ou production).
L'intégration utilise DjangoIntegration et LoggingIntegration.
Les logs INFO et WARNING permettent de conserver le contexte.
Les logs ERROR et CRITICAL déclenchent un événement dans Sentry.

Pour vérifier l'envoi d'un événement dans un environnement de test :

.. code-block:: bash

   python manage.py shell -c "import sentry_sdk; sentry_sdk.capture_message('Test Sentry'); sentry_sdk.flush(timeout=5)"

Vérifier ensuite les événements dans Sentry. Laisser SENTRY_TEST_ON_STARTUP=False
en temps normal. Ne pas envoyer de secrets ni de données personnelles dans les
logs ; vérifier les réglages de confidentialité de Sentry.
