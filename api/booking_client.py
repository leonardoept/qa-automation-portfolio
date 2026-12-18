"""Cliente de la API de Restful Booker.

Es el "Page Object" de la API: los tests piden "creá una reserva"
y no repiten URL, headers ni timeout en cada request.
"""
import requests


class BookingClient:
    def __init__(self, base_url: str, timeout: int = 15):
        self.base_url = base_url
        self.timeout = timeout
        # Session reutiliza la conexión y guarda headers comunes
        self.session = requests.Session()
        self.session.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )

    def _url(self, ruta: str) -> str:
        return f"{self.base_url}{ruta}"

    # --- Autenticación ---
    def pedir_token(self, usuario: str, password: str) -> requests.Response:
        return self.session.post(
            self._url("/auth"),
            json={"username": usuario, "password": password},
            timeout=self.timeout,
        )

    def autenticar(self, usuario: str, password: str) -> str:
        """Pide un token y lo deja en la sesión para PUT, PATCH y DELETE."""
        respuesta = self.pedir_token(usuario, password)
        token = respuesta.json().get("token")
        if not token:
            # Restful Booker responde 200 aunque las credenciales sean malas
            raise ValueError(f"No se obtuvo token: {respuesta.text}")
        self.session.headers["Cookie"] = f"token={token}"
        return token

    # --- Reservas ---
    def listar(self) -> requests.Response:
        return self.session.get(self._url("/booking"), timeout=self.timeout)

    def obtener(self, booking_id: int) -> requests.Response:
        return self.session.get(self._url(f"/booking/{booking_id}"), timeout=self.timeout)

    def crear(self, datos: dict) -> requests.Response:
        return self.session.post(self._url("/booking"), json=datos, timeout=self.timeout)

    def actualizar(self, booking_id: int, datos: dict) -> requests.Response:
        return self.session.put(self._url(f"/booking/{booking_id}"), json=datos, timeout=self.timeout)

    def actualizar_parcial(self, booking_id: int, cambios: dict) -> requests.Response:
        return self.session.patch(self._url(f"/booking/{booking_id}"), json=cambios, timeout=self.timeout)

    def borrar(self, booking_id: int) -> requests.Response:
        return self.session.delete(self._url(f"/booking/{booking_id}"), timeout=self.timeout)