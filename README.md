# Orange County Lettings

Application Django de consultation de biens immobiliers en location et de profils utilisateurs,
refactorisée dans le cadre du projet 13 de la formation Développeur d'application Python
(OpenClassrooms).

## Accès au projet

- [Application en ligne (Render)](https://orange-county-lettings-70so.onrender.com/)
- [Dépôt GitHub](https://github.com/KevinD82/Python-OC-Lettings-FR)
- [Image Docker Hub](https://hub.docker.com/r/kevindelcroix/orange-county-lettings)
- [Documentation technique (sources Sphinx)](docs/index.rst)

L'adresse publique Read the Docs sera ajoutée une fois la publication vérifiée.

## Architecture

- `oc_lettings_site` : configuration générale, accueil et commande de sécurisation des comptes.
- `lettings` : adresses et biens immobiliers.
- `profiles` : profils associés aux utilisateurs Django.

Les données sont stockées dans SQLite. Le projet utilise Python 3.8.10 et Django 3.0
(versions historiques), Pytest et Flake8 pour la qualité, Sentry pour la surveillance,
Gunicorn et WhiteNoise pour le déploiement.

## Démarrage local

Prérequis : Git, Python 3.8.10 et pip.

```bash
git clone https://github.com/KevinD82/Python-OC-Lettings-FR.git
cd Python-OC-Lettings-FR
python -m venv venv
```

Activer le venv :

- Windows PowerShell : `.\venv\Scripts\Activate.ps1`
- Linux/macOS : `source venv/bin/activate`

```bash
python --version
python -m pip install -r requirements.txt
python -m pip check
```

Copier `.env.example` dans `.env` (sans écraser un fichier existant), puis générer une clé :

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Renseigner `DJANGO_SECRET_KEY` avec la clé générée. Pour un usage HTTP local,
utiliser `DJANGO_DEBUG=True`, `DJANGO_SECURE_MODE=False` et
`DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1`. Sans Sentry, définir `SENTRY_ENABLED=False`.

Sauvegarder toute base SQLite existante avant une migration.

```bash
python manage.py migrate
python manage.py check
python manage.py runserver
```

Ouvrir <http://127.0.0.1:8000/>. Pour les données initiales, les variables
d'environnement et les comptes administrateurs, consulter le
[guide d'installation](docs/installation.rst).

Ne jamais versionner le fichier `.env` ni publier de secrets.

## Tests et qualité

```bash
python -m flake8
python -m pytest --cov=. --cov-report=term-missing --cov-fail-under=81
python manage.py makemigrations --check --dry-run
```

Le pipeline exige au moins 81 % de couverture et les tests désactivent Sentry
pour éviter l'envoi d'événements artificiels. Voir [Tests et qualité](docs/tests.rst)
pour plus de détails.

## Docker et déploiement

L'image peut être construite localement ou téléchargée :

```bash
docker build -t orange-county-lettings:local .
docker pull kevindelcroix/orange-county-lettings:latest
```

Avant de lancer un conteneur, configurer un fichier `.env.docker` privé
contenant notamment la clé Django et le mot de passe admin fort ; les fixtures
sont chargées au premier démarrage d'une base neuve.

```bash
docker volume create oc-lettings-data
docker run --name oc-lettings-local -p 127.0.0.1:8000:8000 --env-file .env.docker -v oc-lettings-data:/app/data orange-county-lettings:local
```

Le workflow GitHub Actions contrôle le code sur les push et pull requests.
Sur un push dans `master`, après validation, il publie les images sur Docker Hub
puis déclenche un déploiement Render avec le tag du commit.

- [Exécution Docker](docs/docker.rst)
- [CI/CD et Render](docs/deploiement.rst)
- [Configuration et vérification de Sentry](docs/sentry.rst)

## Générer la documentation HTML

Les dépendances de Sphinx sont séparées de celles de Django.

```bash
python -m pip install -r docs/requirements.txt
python -m sphinx -W --keep-going -b html docs docs/_build/html
```

Ouvrir `docs/_build/html/index.html`. Voir le
[guide de publication Read the Docs](docs/documentation.rst).

## Limites

Ce projet est une démonstration pédagogique. Python 3.8 et Django 3.0 ne sont
plus maintenus. L'offre Render gratuite comporte une mise en veille, des quotas
et un stockage éphémère : les changements de la base SQLite peuvent être perdus.
Les profils sont publics et doivent contenir exclusivement des données fictives.
Voir [Limites et perspectives](docs/limitations.rst) avant toute utilisation réelle.
