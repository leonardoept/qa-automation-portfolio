"""Configuración y fixtures compartidas por todos los tests.

pytest carga este archivo solo: los tests reciben las fixtures
por nombre, sin importarlas.
"""
import os

import pytest

from pages.login_page import LoginPage

# Configuración: se puede cambiar con variables de entorno
UI_BASE_URL = os.getenv("UI_BASE_URL", "https://www.saucedemo.com")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Le da a Playwright una base_url: page.goto("/") abre SauceDemo."""
    return {**browser_context_args, "base_url": UI_BASE_URL}


@pytest.fixture
def usuario_valido():
    return {
        "usuario": os.getenv("SAUCE_USER", "standard_user"),
        "password": os.getenv("SAUCE_PASSWORD", "secret_sauce"),
    }


@pytest.fixture
def login_page(page):
    """Devuelve la página de login ya abierta."""
    login = LoginPage(page)
    login.abrir()
    return login