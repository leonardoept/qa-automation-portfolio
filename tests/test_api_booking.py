"""Tests de API sobre Restful Booker con Pytest + requests.

Es el mismo escenario que en el repo Java con RestAssured:
listar reservas, crear una, consultarla y validar un 404.
"""
import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"

# Restful Booker responde 418 (I'm a teapot) si no se envía Accept: application/json
HEADERS = {"Content-Type": "application/json", "Accept": "application/json"}

RESERVA = {
    "firstname": "Leonardo",
    "lastname": "Perez",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-12-10", "checkout": "2026-12-15"},
    "additionalneeds": "Breakfast",
}


@pytest.fixture
def reserva_creada():
    """Crea una reserva y devuelve su id. La usan los tests que necesitan una reserva existente."""
    respuesta = requests.post(f"{BASE_URL}/booking", json=RESERVA, headers=HEADERS, timeout=15)
    assert respuesta.status_code == 200
    return respuesta.json()["bookingid"]


def test_listar_reservas():
    # 1. Pedir la lista de reservas
    respuesta = requests.get(f"{BASE_URL}/booking", headers=HEADERS, timeout=15)

    # 2. Validar código y que la lista no esté vacía
    assert respuesta.status_code == 200
    reservas = respuesta.json()
    assert isinstance(reservas, list)
    assert len(reservas) > 0
    assert "bookingid" in reservas[0]


def test_crear_reserva():
    # 1. Crear la reserva
    respuesta = requests.post(f"{BASE_URL}/booking", json=RESERVA, headers=HEADERS, timeout=15)

    # 2. Validar código, que devuelve un id y que guardó los datos enviados
    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert isinstance(cuerpo["bookingid"], int)
    assert cuerpo["booking"] == RESERVA


def test_consultar_reserva_creada(reserva_creada):
    # 1. Consultar la reserva que creó la fixture
    respuesta = requests.get(f"{BASE_URL}/booking/{reserva_creada}", headers=HEADERS, timeout=15)

    # 2. Validar que los datos coinciden con los enviados
    assert respuesta.status_code == 200
    reserva = respuesta.json()
    assert reserva["firstname"] == "Leonardo"
    assert reserva["totalprice"] == 150
    assert reserva["bookingdates"]["checkin"] == "2026-12-10"


def test_reserva_inexistente_devuelve_404():
    # 1. Consultar un id que no existe
    respuesta = requests.get(f"{BASE_URL}/booking/999999999", headers=HEADERS, timeout=15)

    # 2. Validar el 404
    assert respuesta.status_code == 404
