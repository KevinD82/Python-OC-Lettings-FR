"""Configuration générale des tests automatisés du projet."""

import os

import pytest


@pytest.hookimpl(tryfirst=True)
def pytest_load_initial_conftests(early_config, parser, args):
    """Désactive Sentry avant l'initialisation de Django."""
    os.environ["SENTRY_ENABLED"] = "False"
