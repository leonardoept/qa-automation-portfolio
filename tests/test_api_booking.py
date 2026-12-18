"""Tests de API sobre Restful Booker: CRUD completo con autenticación."""
import pytest
from jsonschema import validate

from api.esquemas import BOOKING_SCHEMA, CREAR_BOOKING_SCHEMA
from tests.datos import nueva_reserva

pytestmark = pytest.mark.api  # marca todos los tests de este archivo


# ---------- Lectura ----------
@pytest.mark.smoke
def test_listar_reservas(api):
    respuesta = api.listar()

    assert respuesta.status_code == 200
    reservas = respuesta.json()
    assert isinstance(reservas, list)
    assert len(reservas) > 0
    assert "bookingid" in reservas[0]


def test_consultar_reserva_creada(api, reserva_creada):
    respuesta = api.obtener(reserva_creada)

    assert respuesta.status_code == 200
    validate(instance=respuesta.json(), schema=BOOKING_SCHEMA)
    assert respuesta.json() == nueva_reserva()


def test_reserva_inexistente_devuelve_404(api):
    respuesta = api.obtener(999999999)

    assert respuesta.status_code == 404


# ---------- Creación ----------
@pytest.mark.smoke
def test_crear_reserva(api, reservas_a_borrar):
    datos = nueva_reserva()

    respuesta = api.crear(datos)

    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    reservas_a_borrar.append(cuerpo["bookingid"])  # limpieza al final
    validate(instance=cuerpo, schema=CREAR_BOOKING_SCHEMA)
    assert cuerpo["booking"] == datos


# ---------- Actualización ----------
def test_actualizar_reserva_completa(api_autenticada, reserva_creada):
    datos_nuevos = nueva_reserva(firstname="Ana", totalprice=300, depositpaid=False)

    respuesta = api_autenticada.actualizar(reserva_creada, datos_nuevos)

    assert respuesta.status_code == 200
    assert respuesta.json() == datos_nuevos
    # Confirmar con un GET que el cambio quedó guardado
    assert api_autenticada.obtener(reserva_creada).json() == datos_nuevos


def test_actualizar_reserva_parcial(api_autenticada, reserva_creada):
    respuesta = api_autenticada.actualizar_parcial(reserva_creada, {"firstname": "Ana"})

    assert respuesta.status_code == 200
    reserva = respuesta.json()
    assert reserva["firstname"] == "Ana"
    assert reserva["lastname"] == "Perez"  # lo que no se mandó, no cambia


# ---------- Borrado ----------
def test_borrar_reserva(api_autenticada, reserva_creada):
    respuesta = api_autenticada.borrar(reserva_creada)

    # Restful Booker responde 201 al borrar (no 200 ni 204): es una rareza de esta API
    assert respuesta.status_code == 201
    assert api_autenticada.obtener(reserva_creada).status_code == 404


# ---------- Seguridad y negativos ----------
def test_actualizar_sin_token_devuelve_403(api, reserva_creada):
    respuesta = api.actualizar(reserva_creada, nueva_reserva(firstname="Intruso"))

    assert respuesta.status_code == 403


def test_borrar_sin_token_devuelve_403(api, reserva_creada):
    respuesta = api.borrar(reserva_creada)

    assert respuesta.status_code == 403


def test_auth_con_credenciales_invalidas(api):
    respuesta = api.pedir_token("admin", "clave_mala")

    # Responde 200 y no 401: el error viene en el cuerpo
    assert respuesta.status_code == 200
    assert respuesta.json() == {"reason": "Bad credentials"}