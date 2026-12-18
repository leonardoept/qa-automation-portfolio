import re

import pytest
from playwright.sync_api import Page, expect

pytestmark = pytest.mark.ui  # marca todos los tests de este archivo


@pytest.mark.smoke
def test_login_exitoso(page: Page, login_page, usuario_valido):
    login_page.loguearse(usuario_valido["usuario"], usuario_valido["password"])

    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.get_by_text("Products")).to_be_visible()


@pytest.mark.parametrize(
    "usuario, password, mensaje_esperado",
    [
        ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
        ("standard_user", "clave_mala", "Epic sadface: Username and password do not match any user in this service"),
        ("", "secret_sauce", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
    ],
    ids=["usuario_bloqueado", "password_incorrecta", "usuario_vacio", "password_vacia"],
)
def test_login_fallido(page: Page, login_page, usuario, password, mensaje_esperado):
    login_page.loguearse(usuario, password)

    expect(login_page.mensaje_error).to_have_text(mensaje_esperado)
    expect(page).not_to_have_url(re.compile(r".*/inventory\.html"))