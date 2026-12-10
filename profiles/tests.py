"""Tests unitaires et d'intégration de l'application profiles."""

import pytest
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Profile


@pytest.fixture
def sample_profile(db):
    """Crée un utilisateur et son profil pour les tests.

    Paramètres :
        db : Fixture permettant l'accès à la base de données de test.

    Retour :
        Profile : Le profil créé avec son utilisateur associé.
    """
    user = User.objects.create_user(username="testuser")

    return Profile.objects.create(
        user=user,
        favorite_city="Los Angeles",
    )


def test_profile_str():
    """Vérifie que la représentation textuelle retourne le nom d'utilisateur."""
    user = User(username="testuser")
    profile = Profile(user=user)

    assert str(profile) == "testuser"


@pytest.mark.django_db
def test_profile_user_relation(sample_profile):
    """Vérifie la relation entre le profil et son utilisateur.

    Paramètres :
        sample_profile : Profil créé par la fixture de test.
    """
    assert sample_profile.user.username == "testuser"
    assert sample_profile.user.profile == sample_profile


@pytest.mark.django_db
def test_profiles_index(client, sample_profile):
    """Vérifie l'affichage de la liste des profils.

    Paramètres :
        client : Client de test Django.
        sample_profile : Profil créé par la fixture de test.
    """
    response = client.get(reverse("profiles:index"))

    assert response.status_code == 200
    assert "profiles/index.html" in [t.name for t in response.templates]
    assert sample_profile in response.context["profiles_list"]
    assert sample_profile.user.username.encode() in response.content


@pytest.mark.django_db
def test_profile_detail(client, sample_profile):
    """Vérifie l'affichage des informations détaillées d'un profil.

    Paramètres :
        client : Client de test Django.
        sample_profile : Profil créé par la fixture de test.
    """
    response = client.get(
        reverse(
            "profiles:profile",
            kwargs={"username": sample_profile.user.username},
        )
    )

    assert response.status_code == 200
    assert "profiles/profile.html" in [t.name for t in response.templates]
    assert response.context["profile"] == sample_profile
    assert sample_profile.favorite_city.encode() in response.content


@pytest.mark.django_db
def test_profile_not_found(client):
    """Vérifie le retour d'une erreur 404 pour un profil inexistant.

    Paramètres :
        client : Client de test Django.
    """
    response = client.get(
        reverse("profiles:profile", kwargs={"username": "unknown_user"})
    )

    assert response.status_code == 404
