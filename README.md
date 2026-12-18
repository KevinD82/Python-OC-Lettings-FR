# Orange County Lettings

Projet 13 OpenClassrooms : amélioration d'un site Django qui permet de consulter des locations et des profils utilisateurs.

- [Site en ligne](https://orange-county-lettings-70so.onrender.com/)
- [Documentation](https://orange-county-lettings-kevind82.readthedocs.io/fr/latest/)
- [Image Docker Hub](https://hub.docker.com/r/kevindelcroix/orange-county-lettings)

## Installation

Prérequis : Git et Python 3.8.10 (Django 3.0).

```bash
git clone https://github.com/KevinD82/Python-OC-Lettings-FR.git
cd Python-OC-Lettings-FR
python -m venv venv
```

Activer le venv : `.\venv\Scripts\Activate.ps1` sous Windows ou `source venv/bin/activate` sous Linux/macOS.

```bash
python -m pip install -r requirements.txt
```

Copier `.env.example` dans `.env` et le configurer en suivant le [guide d'installation](docs/installation.rst).
Ne jamais publier ce fichier. Sauvegarder la base existante avant les migrations.

```bash
python manage.py migrate
python manage.py runserver
```

Ouvrir http://127.0.0.1:8000/.

## Tests

```bash
python -m flake8
python -m pytest --cov=. --cov-report=term-missing --cov-fail-under=81
```

## Déploiement

GitHub Actions exécute Flake8 et les tests à chaque push.

Sur la branche master, si les tests réussissent :

1. L'image Docker est construite et publiée sur Docker Hub.
2. Le déploiement est déclenché sur Render.
3. La nouvelle version du site est mise en ligne.

Le déploiement nécessite un compte Docker Hub, un service Render
et la configuration des secrets dans GitHub Actions.

Pour plus de détails, consulter le [guide de déploiement](docs/deploiement.rst).

Sentry permet de surveiller les erreurs de l'application.

Ce site est une démonstration : les versions de Python et Django
ne sont plus maintenues et le stockage gratuit de Render n'est pas permanent.