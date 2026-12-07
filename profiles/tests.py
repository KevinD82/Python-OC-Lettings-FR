import pytest
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Profile


@pytest.fixture
def sample_profile(db):
    user = User.objects.create_user(username="testuser")

    return Profile.objects.create(
        user=user,
        favorite_city="Los Angeles",
    )


def test_profile_str():
    user = User(username="testuser")
    profile = Profile(user=user)

    assert str(profile) == "testuser"


@pytest.mark.django_db
def test_profile_user_relation(sample_profile):
    assert sample_profile.user.username == "testuser"
    assert sample_profile.user.profile == sample_profile


@pytest.mark.django_db
def test_profiles_index(client, sample_profile):
    response = client.get(reverse("profiles:index"))

    assert response.status_code == 200
    assert "profiles/index.html" in [t.name for t in response.templates]
    assert sample_profile in response.context["profiles_list"]
    assert sample_profile.user.username.encode() in response.content


@pytest.mark.django_db
def test_profile_detail(client, sample_profile):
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
    response = client.get(
        reverse("profiles:profile", kwargs={"username": "unknown_user"})
    )

    assert response.status_code == 404
