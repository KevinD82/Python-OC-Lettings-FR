CI/CD et déploiement sur Render
===============================

Description du pipeline
-----------------------

Le workflow ``.github/workflows/ci-cd.yml`` automatise la validation du code
et, uniquement lors d'un push sur master, sa publication et son déploiement.

.. code-block:: text

   Push ou pull request sur GitHub
                |
                v
   TEST : Flake8 + pytest + couverture >= 81 %
                |
       Succès et push sur master ?
             /      \
           non       oui
           |          |
          Fin         v
   BUILD : construction et publication Docker Hub
                      |
                      v
   DEPLOY : appel du hook Render avec le SHA du commit
                      |
                      v
   Render : démarrage, migrations, initialisation, Gunicorn
                      |
                      v
   Site HTTPS et surveillance Sentry

Le job test utilise un conteneur Python 3.8.10-slim avec des variables dédiées
aux tests (Sentry désactivé et clé de test non destinée à la production).

Le job build dépend de test, se connecte à Docker Hub, construit l'image et
la publie avec deux tags : le SHA complet du commit et latest. La connexion
au registre est ensuite fermée.

Le job deploy dépend de build. Il appelle le deploy hook Render en
transmettant le paramètre imgURL avec le nom de l'image
(docker.io/kevindelcroix/orange-county-lettings) et le tag du SHA du commit. Ainsi, Render reçoit précisément la
version construite par le workflow. Une réponse HTTP valide confirme que la
demande de déploiement a été acceptée, pas que l'application a fini de
démarrer.

Secrets GitHub
--------------

Configurer dans les paramètres du dépôt, rubrique Secrets and variables >
Actions, les secrets suivants :

.. list-table::
   :header-rows: 1
   :widths: 42 58

   * - Secret
     - Usage
   * - DOCKERHUB_USERNAME
     - Compte autorisé à publier l'image.
   * - DOCKERHUB_TOKEN
     - Jeton Docker Hub autorisé à publier.
   * - RENDER_DEPLOY_HOOK_URL
     - URL secrète déclenchant le déploiement Render.

Ne jamais afficher ces valeurs dans le code ou les logs. En cas de
compromission, révoquer ou régénérer le secret concerné et actualiser la CI.

Configuration Render
--------------------

Le service de démonstration utilise un Web Service de type image Docker
préconstruite (kevindelcroix/orange-county-lettings:latest). Il ne construit
pas une seconde image depuis GitHub. Configurer le chemin du health check sur
``/``, récupérer le deploy hook du service et l'enregistrer dans GitHub.

URL du service : https://orange-county-lettings-70so.onrender.com/.

Renseigner dans l'environnement du service :

.. code-block:: text

   DJANGO_DEBUG=False
   DJANGO_SECURE_MODE=True
   DJANGO_TRUST_PROXY=True
   DJANGO_ALLOWED_HOSTS=orange-county-lettings-70so.onrender.com
   DJANGO_DB_PATH=/app/data/oc-lettings-site.sqlite3
   SENTRY_ENABLED=True
   SENTRY_ENVIRONMENT=production
   SENTRY_TEST_ON_STARTUP=False

Adapter DJANGO_ALLOWED_HOSTS si l'hébergeur attribue un autre domaine
(sans https:// ni chemin). Définir aussi DJANGO_SECRET_KEY,
DJANGO_ADMIN_PASSWORD et SENTRY_DSN avec les valeurs privées. Si Sentry
n'est pas utilisé, désactiver SENTRY_ENABLED. Le mode de confiance du proxy
est réservé au déploiement derrière le proxy HTTPS de Render. Gunicorn
utilise automatiquement le PORT fourni par l'hébergeur.

SECURE_MODE active les cookies de session et CSRF sécurisés, la redirection
HTTPS et HSTS (3600 secondes, sans sous-domaines ni preload dans ce projet).
Ces réglages ne rendent pas les versions historiques de Python et Django
maintenues ou adaptées à un service commercial.

Validation d'un déploiement
---------------------------

#. Vérifier le résultat des jobs test, build et deploy dans GitHub Actions.
#. Vérifier le SHA de l'image publiée sur Docker Hub.
#. Dans Render, suivre le déploiement jusqu'à ce que le service soit actif.
#. Contrôler les logs : migrations, fixtures si base neuve, sécurisation
   des comptes, collecte statique et lancement de Gunicorn.
#. Ouvrir le site HTTPS, vérifier les listes, détails, ressources statiques
   et accès admin. Vérifier la remontée Sentry si elle est activée.

En cas d'erreur, identifier le job ou le démarrage défaillant avant une
nouvelle livraison. Une erreur DisallowedHost signifie notamment que le nom
d'hôte réel n'est pas autorisé. Vérifier les variables Render plutôt que
désactiver les protections.

Un retour à une image précédente est possible par le tag du commit ou via les
options de rollback disponibles dans Render. Le rollback du code ne restaure
pas une base SQLite perdue et n'annule pas automatiquement ses migrations.

Références : `GitHub Actions <https://docs.github.com/actions>`_,
`Render : images préconstruites <https://render.com/docs/deploying-an-image>`_,
`Render : deploy hooks <https://render.com/docs/deploy-hooks>`_.
