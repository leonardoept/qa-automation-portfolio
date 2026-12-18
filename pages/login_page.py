from playwright.sync_api import Page


class LoginPage:
    """Page Object de la pantalla de login de SauceDemo.

    Guarda en un solo lugar los localizadores y las acciones de la página.
    Si mañana cambia un botón, se corrige acá y no en cada test.
    Las validaciones (expect) quedan en los tests, no en la página.
    """

    URL = "/"  # la base_url viene de conftest.py

    def __init__(self, page: Page):
        self.page = page
        # Localizadores: cómo encontrar cada elemento
        self.campo_usuario = page.get_by_placeholder("Username")
        self.campo_password = page.get_by_placeholder("Password")
        self.boton_login = page.get_by_role("button", name="Login")
        self.mensaje_error = page.locator('[data-test="error"]')

    def abrir(self):
        """Navega a la página de login."""
        self.page.goto(self.URL)

    def loguearse(self, usuario: str, password: str):
        """Completa usuario y contraseña y hace clic en Login."""
        self.campo_usuario.fill(usuario)
        self.campo_password.fill(password)
        self.boton_login.click()
