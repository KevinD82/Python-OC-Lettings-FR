"""Tests unitaires et d'intégration de l'application lettings."""

from unittest.mock import patch

import pytest
from django.test import override_settings
from django.urls import reverse

from .models import Address, Letting


@pytest.fixture
def sample_letting(db):
    """Crée une adresse et une location pour les tests.

    Paramètres :
        db : Fixture permettant l'accès à la base de données de test.

    Retour :
        Letting : La location créée avec son adresse associée.
    """
    address = Address.objects.create(
        number=12,
        street="Main Street",
        city="Los Angeles",
        state="CA",
        zip_code=90001,
        country_iso_code="USA",
    )

    return Letting.objects.create(
        title="Beautiful apartment",
        address=address,
    )


def test_address_str():
    """Vérifie la représentation textuelle d'une adresse."""
    address = Address(
        number=12,
        street="Main Street",
        city="Los Angeles",
        state="CA",
        zip_code=90001,
        country_iso_code="USA",
    )

    assert str(address) == "12 Main Street"


def test_letting_str():
    """Vérifie que la représentation textuelle retourne le titre."""
    letting = Letting(title="Beautiful apartment")

    assert str(letting) == "Beautiful apartment"


@pytest.mark.django_db
def test_lettings_index(client, sample_letting):
    """Vérifie l'affichage de la liste des locations.

    Paramètres :
        client : Client de test Django.
        sample_letting : Location créée par la fixture de test.
    """
    response = client.get(reverse("lettings:index"))

    assert response.status_code == 200
    assert "lettings/index.html" in [t.name for t in response.templates]
    assert sample_letting in response.context["lettings_list"]
    assert sample_letting.title.encode() in response.content


@pytest.mark.django_db
def test_letting_detail(client, sample_letting):
    """Vérifie l'affichage des informations détaillées d'une location.

    Paramètres :
        client : Client de test Django.
        sample_letting : Location créée par la fixture de test.
    """
    response = client.get(
        reverse("lettings:letting", kwargs={"letting_id": sample_letting.id})
    )

    assert response.status_code == 200
    assert "lettings/letting.html" in [t.name for t in response.templates]
    assert response.context["title"] == sample_letting.title
    assert response.context["address"] == sample_letting.address


@pytest.mark.django_db
def test_letting_not_found(client):
    """Vérifie le retour d'une erreur 404 pour une location inexistante.

    Paramètres :
        client : Client de test Django.
    """
    with patch("lettings.views.logger.warning") as mock_warning:
        response = client.get(
            reverse("lettings:letting", kwargs={"letting_id": 999999})
        )

    assert response.status_code == 404
    mock_warning.assert_called_once_with("Letting not found: ID=%s", 999999)


@pytest.mark.django_db
@override_settings(DEBUG=False)
def test_lettings_index_error(client):
    """Vérifie la journalisation d'une erreur lors de l'affichage de la liste.

    Paramètres :
        client : Client de test Django.
    """
    client.raise_request_exception = False

    with patch(
        "lettings.views.Letting.objects.all",
        side_effect=RuntimeError("Database error"),
    ):
        with patch("lettings.views.logger.exception") as mock_exception:
            response = client.get(reverse("lettings:index"))

    assert response.status_code == 500
    assert "500.html" in [t.name for t in response.templates]
    mock_exception.assert_called_once_with("Error while displaying the lettings list")


@pytest.mark.django_db
@override_settings(DEBUG=False)
def test_letting_detail_error(client):
    """Vérifie la journalisation d'une erreur lors de l'affichage d'une location.

    Paramètres :
        client : Client de test Django.
    """
    client.raise_request_exception = False

    with patch(
        "lettings.views.get_object_or_404",
        side_effect=RuntimeError("Database error"),
    ):
        with patch("lettings.views.logger.exception") as mock_exception:
            response = client.get(reverse("lettings:letting", kwargs={"letting_id": 1}))

    assert response.status_code == 500
    assert "500.html" in [t.name for t in response.templates]
    mock_exception.assert_called_once_with("Error while displaying letting: ID=%s", 1)
