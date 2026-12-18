Déploiement
===========

GitHub Actions
--------------

Le fichier .github/workflows/ci-cd.yml lance Flake8 et les tests lors des push
et pull requests. Si les tests réussissent sur un push dans master :

#. Une image Docker est construite et publiée sur Docker Hub (tags latest et SHA du commit).
#. GitHub Actions déclenche le déploiement sur Render avec le tag du commit.

Les secrets DOCKERHUB_USERNAME, DOCKERHUB_TOKEN et RENDER_DEPLOY_HOOK_URL
sont configurés dans GitHub Actions et ne doivent pas apparaître dans le code.

Render
------

Le Web Service Render utilise l'image Docker publiée et le health check /.
Configurer les variables suivantes sur Render :

.. code-block:: text

   DJANGO_DEBUG=False
   DJANGO_SECURE_MODE=True
   DJANGO_TRUST_PROXY=True
   DJANGO_ALLOWED_HOSTS=orange-county-lettings-70so.onrender.com
   DJANGO_DB_PATH=/app/data/oc-lettings-site.sqlite3
   SENTRY_ENABLED=True
   SENTRY_ENVIRONMENT=production
   SENTRY_TEST_ON_STARTUP=False

Ajouter DJANGO_SECRET_KEY, DJANGO_ADMIN_PASSWORD et SENTRY_DSN avec des
valeurs privées. Si Sentry n'est pas utilisé, le désactiver.
Activer la confiance du proxy uniquement derrière un proxy HTTPS de confiance.
Gunicorn utilise le port fourni par Render.

Après un déploiement, vérifier les jobs GitHub Actions, les logs Render et
le site : https://orange-county-lettings-70so.onrender.com/.

.. toctree::
   :maxdepth: 1

   docker
   limitations
   documentation
