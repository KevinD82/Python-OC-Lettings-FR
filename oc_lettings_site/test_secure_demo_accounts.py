"""Tests de la commande de sécurisation des comptes de démonstration."""

import pytest
from django.contrib.auth.models import User
from django.core.management import call_command
from django.core.management.base import CommandError


@pytest.fixture
def admin_user(db):
    """Crée un administrateur dans la base de test."""
    return User.objects.create_superuser(
        username="admin",
        email="admin@example.com",
        password="old-password",
    )


@pytest.mark.django_db
def test_admin_password(admin_user, monkeypatch):
    """Vérifie la modification du mot de passe administrateur."""
    monkeypatch.setenv("DJANGO_ADMIN_PASSWORD", "new-test-password")

    call_command("secure_demo_accounts")

    admin_user.refresh_from_db()

    assert admin_user.check_password("new-test-password")
    assert not admin_user.check_password("old-password")


@pytest.mark.django_db
def test_demo_passwords(admin_user, monkeypatch):
    """Vérifie la neutralisation des mots de passe de démonstration."""
    monkeypatch.setenv("DJANGO_ADMIN_PASSWORD", "new-test-password")

    usernames = [
        "4meRomance",
        "AirWow",
        "DavWin",
        "HeadlinesGazer",
    ]

    for username in usernames:
        User.objects.create_user(
            username=username,
            password="demo-password",
        )

    call_command("secure_demo_accounts")

    for username in usernames:
        user = User.objects.get(username=username)
        assert not user.has_usable_password()


@pytest.mark.django_db
def test_other_user_preserved(admin_user, monkeypatch):
    """Vérifie que les autres comptes ne sont pas modifiés."""
    monkeypatch.setenv("DJANGO_ADMIN_PASSWORD", "new-test-password")

    user = User.objects.create_user(
        username="other_user",
        password="test-password",
    )

    call_command("secure_demo_accounts")

    user.refresh_from_db()

    assert user.check_password("test-password")


@pytest.mark.django_db
def test_missing_password(admin_user, monkeypatch):
    """Vérifie le refus de la commande sans mot de passe."""
    monkeypatch.delenv("DJANGO_ADMIN_PASSWORD", raising=False)

    with pytest.raises(CommandError):
        call_command("secure_demo_accounts")

    admin_user.refresh_from_db()

    assert admin_user.check_password("old-password")


@pytest.mark.django_db
def test_missing_admin(monkeypatch):
    """Vérifie le refus de la commande sans administrateur."""
    monkeypatch.setenv("DJANGO_ADMIN_PASSWORD", "new-test-password")

    with pytest.raises(CommandError):
        call_command("secure_demo_accounts")


@pytest.mark.django_db
def test_command_idempotence(admin_user, monkeypatch):
    """Vérifie la stabilité des mots de passe après deux exécutions."""
    monkeypatch.setenv("DJANGO_ADMIN_PASSWORD", "new-test-password")

    call_command("secure_demo_accounts")

    admin_user.refresh_from_db()
    first_password_hash = admin_user.password

    call_command("secure_demo_accounts")

    admin_user.refresh_from_db()

    assert admin_user.password == first_password_hash


@pytest.mark.django_db
def test_weak_admin_password(admin_user, monkeypatch):
    """Vérifie le refus d'un mot de passe administrateur trop faible."""
    monkeypatch.setenv("DJANGO_ADMIN_PASSWORD", "123456")

    with pytest.raises(CommandError, match="exigences de sécurité"):
        call_command("secure_demo_accounts")

    admin_user.refresh_from_db()

    assert admin_user.check_password("old-password")
