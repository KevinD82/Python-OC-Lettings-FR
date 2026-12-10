# Orange County Lettings

## Résumé

Site web d'Orange County Lettings permettant de consulter des biens immobiliers en location et des profils utilisateurs.

L'application repose sur le framework Django et dispose d'une architecture modulaire, de tests automatisés et d'un système de surveillance des erreurs avec Sentry.

## Architecture du projet

Le projet est organisé en trois applications Django :

- `oc_lettings_site` : configuration générale et page d'accueil.
- `lettings` : gestion des biens immobiliers et des adresses.
- `profiles` : gestion des profils utilisateurs.

## Développement local

### Prérequis

- Compte GitHub avec accès en lecture au dépôt.
- Git CLI.
- SQLite3 CLI (facultatif, pour consulter directement la base de données).
- Python 3.8.10 (version utilisée et validée pour le projet).

Dans le reste de la documentation, il est supposé que la commande `python` exécute l'interpréteur Python attendu.

### macOS / Linux

#### Cloner le dépôt

```bash
cd /path/to/put/project/in
git clone https://github.com/OpenClassrooms-Student-Center/Python-OC-Lettings-FR.git
cd Python-OC-Lettings-FR
```

Utiliser l'adresse du dépôt de la version refactorisée du projet lorsqu'elle est disponible.

#### Créer l'environnement virtuel

```bash
python -m venv venv
source venv/bin/activate
```

Si le module venv est manquant sur Ubuntu :

```bash
sudo apt-get install python3-venv
```

Vérifier l'environnement :

```bash
which python
python --version
which pip
```

Pour désactiver l'environnement virtuel :

```bash
deactivate
```

#### Installer les dépendances

```bash
python -m pip install --requirement requirements.txt
```

Vérifier la cohérence des dépendances :

```bash
python -m pip check
```

#### Configurer les variables d'environnement

Copier le fichier `.env.example` vers un fichier `.env` à la racine du projet :

```bash
cp .env.example .env
```

Générer une clé secrète Django :

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Renseigner la clé générée dans la variable `DJANGO_SECRET_KEY` du fichier `.env`.

Les variables disponibles sont les suivantes :

| Variable | Description |
|---|---|
| `DJANGO_SECRET_KEY` | Clé secrète utilisée par Django. |
| `DJANGO_DEBUG` | Activation du mode débogage. |
| `DJANGO_ALLOWED_HOSTS` | Liste des hôtes autorisés, séparés par des virgules. |
| `SENTRY_DSN` | Adresse de connexion au projet Sentry. |
| `SENTRY_ENVIRONMENT` | Environnement associé aux événements Sentry. |
| `SENTRY_ENABLED` | Activation de la surveillance Sentry. |

En développement local :

```dotenv
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
SENTRY_ENVIRONMENT=development
SENTRY_ENABLED=True
```

Le fichier `.env` contient des données de configuration sensibles et ne doit jamais être versionné.

Le fichier `.env.example` fournit un modèle de configuration sans données sensibles.

#### Exécuter le site

Appliquer les migrations :

```bash
python manage.py migrate
```

Vérifier la configuration Django :

```bash
python manage.py check
```

Démarrer le serveur de développement :

```bash
python manage.py runserver
```

Accéder au site depuis un navigateur :

- Accueil : http://localhost:8000/
- Locations : http://localhost:8000/lettings/
- Profils : http://localhost:8000/profiles/
- Administration : http://localhost:8000/admin/

Vérifier que le site fonctionne et qu'il est possible de consulter les profils et les locations existants.

#### Linting

Exécuter l'analyse statique du code :

```bash
python -m flake8
```

La configuration de Flake8 est définie dans le fichier `setup.cfg`.

#### Tests unitaires et d'intégration

Exécuter les tests automatisés :

```bash
python -m pytest
```

Exécuter les tests avec un rapport de couverture :

```bash
python -m pytest --cov --cov-report=term-missing
```

Générer un rapport HTML de couverture :

```bash
python -m pytest --cov --cov-report=html
```

Le rapport HTML est disponible dans le fichier `htmlcov/index.html`.

Les tests couvrent notamment :

- Les modèles Django.
- Les relations entre les modèles.
- Les vues et les réponses HTTP.
- Les pages personnalisées 404 et 500.
- La journalisation des erreurs.
- La désactivation de Sentry pendant les tests.

Sentry est automatiquement désactivé pendant l'exécution de Pytest grâce au plugin local `pytest_config.py`.

Cette configuration évite l'envoi des erreurs simulées et des logs de test vers Sentry.

La configuration de la couverture est définie dans `setup.cfg`.

#### Base de données

Le projet utilise une base de données SQLite.

Ouvrir la base de données :

```bash
sqlite3 oc-lettings-site.sqlite3
```

Afficher les tables :

```sql
.tables
```

Afficher la structure de la table des profils :

```sql
PRAGMA table_info(profiles_profile);
```

Afficher les profils dont la ville favorite commence par B :

```sql
SELECT user_id, favorite_city
FROM profiles_profile
WHERE favorite_city LIKE 'B%';
```

Les principales tables applicatives sont :

| Table | Description |
|---|---|
| `lettings_address` | Adresses des biens immobiliers. |
| `lettings_letting` | Biens immobiliers en location. |
| `profiles_profile` | Profils utilisateurs. |
| `auth_user` | Utilisateurs Django. |

Quitter SQLite :

```sql
.quit
```

#### Panel d'administration

Accéder à l'administration Django :

http://localhost:8000/admin/

Pour créer un nouvel administrateur :

```bash
python manage.py createsuperuser
```

Pour modifier le mot de passe d'un administrateur existant :

```bash
python manage.py changepassword admin
```

Les identifiants d'administration ne doivent pas être enregistrés dans le code source ou dans la documentation.

### Windows

Les instructions précédentes s'appliquent également à Windows avec PowerShell, en adaptant les commandes suivantes.

Activer l'environnement virtuel :

```powershell
.\venv\Scripts\Activate.ps1
```

Copier le fichier de configuration :

```powershell
Copy-Item .env.example .env
```

Vérifier l'emplacement de Python et de pip :

```powershell
(Get-Command python).Path
(Get-Command pip).Path
```

Les autres commandes Python, Django et Pytest restent identiques.

## Surveillance et journalisation avec Sentry

### Présentation

Sentry permet de surveiller l'application, de centraliser les logs et de détecter les exceptions rencontrées pendant son fonctionnement.

L'intégration repose sur :

- `sentry-sdk` : SDK Python de Sentry.
- `DjangoIntegration` : intégration des exceptions Django.
- `LoggingIntegration` : intégration du module de journalisation Python.
- `python-dotenv` : chargement des variables d'environnement locales.

### Configuration de Sentry

1. Créer un compte sur https://sentry.io/.
2. Créer un projet utilisant la plateforme Django.
3. Activer les fonctionnalités Error Monitoring et Logging.
4. Récupérer le DSN depuis les paramètres du projet, dans la rubrique Client Keys (DSN).
5. Renseigner le DSN dans le fichier `.env`.

```dotenv
SENTRY_DSN=
SENTRY_ENVIRONMENT=development
SENTRY_ENABLED=True
```

Renseigner la valeur réelle du DSN après `SENTRY_DSN=`.

L'intégration Sentry est configurée dans le fichier `oc_lettings_site/settings.py`.

Lorsque le DSN n'est pas renseigné ou que la variable `SENTRY_ENABLED` est désactivée, l'application fonctionne sans surveillance Sentry.

### Niveaux de journalisation

Les applications utilisent le module standard `logging` de Python.

| Niveau | Description |
|---|---|
| `INFO` | Fonctionnement normal de l'application. |
| `WARNING` | Situation inhabituelle, notamment une ressource inexistante. |
| `ERROR` | Erreur inattendue rencontrée par l'application. |

Les logs sont configurés dans `oc_lettings_site/settings.py` et ajoutés aux endroits stratégiques des vues.

Les erreurs inattendues sont journalisées avec `logger.exception()` afin de conserver leur trace d'exécution.

Les exceptions sont ensuite propagées à Django afin de préserver le comportement des pages d'erreur personnalisées.

### Vérification de la connexion

Envoyer un événement de test :

```bash
python manage.py shell -c "import sentry_sdk; sentry_sdk.capture_message('Test Sentry'); sentry_sdk.flush(timeout=5)"
```

Vérifier la présence de l'événement dans la rubrique Issues du tableau de bord Sentry.

### Vérification des logs

Envoyer des messages de test :

```bash
python manage.py shell -c "import logging; import sentry_sdk; logger = logging.getLogger('oc_lettings_site'); logger.info('Test INFO'); logger.warning('Test WARNING'); logger.error('Test ERROR'); sentry_sdk.flush(timeout=5)"
```

Consulter les messages dans la rubrique Explore, puis Logs du tableau de bord Sentry.

Il est également possible de consulter les différentes pages du site pour vérifier la remontée des logs applicatifs.

### Confidentialité et sécurité

Les données sensibles de configuration sont stockées dans des variables d'environnement et ne sont pas versionnées.

La collecte automatique des informations utilisateurs est limitée dans la configuration du SDK Sentry.

Les protections suivantes sont configurées dans les paramètres Security & Privacy du projet Sentry :

- Data Scrubber.
- Use Default Scrubbers.
- Prevent Storing of IP Addresses.
- Filtrage de champs sensibles supplémentaires.

Les messages de journalisation personnalisés évitent d'inclure directement les noms d'utilisateurs, les mots de passe et les autres données personnelles inutiles.

Les données transmises doivent néanmoins être contrôlées avant la mise en production, notamment les URL, les métadonnées des requêtes HTTP et les traces d'exception.

### Configuration en production

En production, les variables d'environnement doivent être renseignées dans l'environnement d'exécution de l'application.

Les paramètres suivants doivent notamment être adaptés :

```dotenv
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=
SENTRY_ENVIRONMENT=production
SENTRY_ENABLED=True
```

La variable `DJANGO_ALLOWED_HOSTS` doit contenir les noms d'hôtes autorisés en production.

Une clé secrète Django dédiée à la production doit également être utilisée.

Les identifiants sensibles ne doivent jamais être intégrés au dépôt Git ni à l'image Docker.

## Documentation de référence

- Django : https://docs.djangoproject.com/
- Sentry : https://docs.sentry.io/
- Pytest : https://docs.pytest.org/
- Coverage.py : https://coverage.readthedocs.io/
- Flake8 : https://flake8.pycqa.org/