"""Configuración y fixtures compartidas por todos los tests.

pytest carga este archivo solo: los tests reciben las fixtures
por nombre, sin importarlas.
"""
import os

import pytest

from pages.login_page import LoginPage
from api.booking_client import BookingClient
from tests.datos import nueva_reserva

# Configuración: se puede cambiar con variables de entorno
UI_BASE_URL = os.getenv("UI_BASE_URL", "https://www.saucedemo.com")
API_BASE_URL = os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com")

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

@pytest.fixture(scope="session")
def api():
    """Cliente sin token: para GET y POST, que no piden autenticación."""
    return BookingClient(API_BASE_URL)


@pytest.fixture(scope="session")
def api_autenticada():
    """Cliente con token: para PUT, PATCH y DELETE."""
    cliente = BookingClient(API_BASE_URL)
    cliente.autenticar(
        os.getenv("BOOKER_USER", "admin"),
        os.getenv("BOOKER_PASSWORD", "password123"),
    )
    return cliente


@pytest.fixture
def reservas_a_borrar(api_autenticada):
    """Junta los ids que crea cada test y los borra al terminar,
    aunque el test falle."""
    ids = []
    yield ids
    for booking_id in ids:
        api_autenticada.borrar(booking_id)


@pytest.fixture
def reserva_creada(api, reservas_a_borrar):
    """Crea una reserva, la anota para borrarla al final y devuelve su id."""
    respuesta = api.crear(nueva_reserva())
    assert respuesta.status_code == 200, respuesta.text
    booking_id = respuesta.json()["bookingid"]
    reservas_a_borrar.append(booking_id)
    return booking_id