import re
import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


def test_login_exitoso(page: Page):
    login = LoginPage(page)

    # 1. Abrir la página de login
    login.abrir()

    # 2. Loguearse con un usuario válido
    login.loguearse("standard_user", "secret_sauce")

    # 3. Validar que llegamos a la página de productos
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
def test_login_fallido(page: Page, usuario, password, mensaje_esperado):
    login = LoginPage(page)

    # 1. Abrir la página de login
    login.abrir()

    # 2. Intentar loguearse con los datos de cada caso
    login.loguearse(usuario, password)

    # 3. Validar el mensaje de error y que NO pasamos a productos
    expect(login.mensaje_error).to_have_text(mensaje_esperado)
    expect(page).not_to_have_url(re.compile(r".*/inventory\.html"))
