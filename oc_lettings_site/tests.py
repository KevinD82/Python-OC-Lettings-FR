"""Tests de la page d'accueil et des pages d'erreur personnalisées."""

from unittest.mock import patch

import sentry_sdk
from django.test import override_settings
from django.urls import reverse


def test_index(client):
    """Vérifie le chargement de la page d'accueil et le template utilisé.

    Paramètres :
        client : Client de test Django fourni par pytest-django.
    """
    response = client.get(reverse("index"))

    assert response.status_code == 200
    assert "index.html" in [template.name for template in response.templates]


@override_settings(DEBUG=False)
def test_custom_404(client):
    """Vérifie l'affichage de la page d'erreur 404 personnalisée.

    Paramètres :
        client : Client de test Django fourni par pytest-django.
    """
    response = client.get("/page-inexistante/")

    assert response.status_code == 404
    assert "404.html" in [template.name for template in response.templates]
    assert b"Page not found" in response.content
    assert b"Back to home" in response.content


@override_settings(DEBUG=False)
def test_custom_500(client):
    """Vérifie l'affichage de la page d'erreur 500 personnalisée.

    Simule une erreur interne du serveur à l'aide d'un mock.

    Paramètres :
        client : Client de test Django fourni par pytest-django.
    """
    client.raise_request_exception = False

    with patch(
        "oc_lettings_site.views.render",
        side_effect=RuntimeError("Test server error"),
    ):
        response = client.get(reverse("index"))

    assert response.status_code == 500
    assert "500.html" in [template.name for template in response.templates]
    assert b"Internal server error" in response.content
    assert b"Back to home" in response.content


def test_sentry_disabled(settings):
    """Vérifie que Sentry est désactivé pendant les tests automatisés."""
    assert settings.SENTRY_ENABLED is False
    assert not sentry_sdk.is_initialized()
