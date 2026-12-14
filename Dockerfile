# Image Python correspondant à la version du projet
FROM python:3.8.10-slim

# Configuration de Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Emplacement de la base de données SQLite
ENV DJANGO_DB_PATH=/app/data/oc-lettings-site.sqlite3

# Répertoire de travail dans le conteneur
WORKDIR /app

# Installation des dépendances Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source de l'application
COPY . .

# Création d'un utilisateur non privilégié
RUN useradd --create-home appuser \
    && mkdir -p /app/data \
    && chmod +x /app/entrypoint.sh \
    && chown -R appuser:appuser /app

# Utilisation de l'utilisateur non privilégié
USER appuser

# Port utilisé par l'application
EXPOSE 8000

# Exécution du script de démarrage
ENTRYPOINT ["/app/entrypoint.sh"]