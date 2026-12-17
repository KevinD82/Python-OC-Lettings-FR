#!/bin/sh

# Arrêt du script en cas d'erreur
set -e

# Emplacement de la base de données
export DJANGO_DB_PATH="${DJANGO_DB_PATH:-/app/data/oc-lettings-site.sqlite3}"

# Fichier indiquant que les données ont été initialisées
INIT_FILE="${DJANGO_DB_PATH}.initialized"

# Application des migrations Django
python manage.py migrate --noinput

# Initialisation des données de démonstration
if [ ! -f "$INIT_FILE" ]; then
    echo "Initialisation de la base de données..."

    python manage.py loaddata \
        fixtures/users.json \
        fixtures/lettings.json \
        fixtures/profiles.json

    python manage.py secure_demo_accounts

    touch "$INIT_FILE"
else
    # Sécurisation des comptes de démonstration
    python manage.py secure_demo_accounts
fi

# Collecte des fichiers statiques
python manage.py collectstatic --noinput

# Démarrage du serveur Gunicorn sur le port fourni par l'hébergeur
exec gunicorn oc_lettings_site.wsgi:application --bind "0.0.0.0:${PORT:-8000}"
