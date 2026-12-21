# 🧪 QA Automation Portfolio – Playwright + Pytest + API

[![Tests](https://github.com/leonardoept/qa-automation-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/leonardoept/qa-automation-portfolio/actions/workflows/tests.yml)
📊 [Reporte Allure de la última corrida](https://leonardoept.github.io/qa-automation-portfolio/)

Proyecto de automatización de pruebas en Python con dos capas:

- **UI end-to-end** sobre [SauceDemo](https://www.saucedemo.com/), una aplicación de e-commerce de práctica.
- **API REST** sobre [Restful Booker](https://restful-booker.herokuapp.com/), una API de reservas de práctica.

Forma parte de mi transición de QA manual a **QA Automation**, aplicando buenas prácticas de diseño de casos de prueba que uso desde hace años en testing funcional.

## 🛠️ Tecnologías
- **Python 3**
- **Playwright** (API síncrona) – automatización de navegador
- **Pytest** + **pytest-playwright** – ejecución, fixtures, markers y parametrización
- **Page Object Model** – separación entre páginas y tests
- **requests** (`Session`) – tests de API REST
- **jsonschema** – validación de la forma de las respuestas
- **Git / GitHub Actions** – control de versiones e integración continua

## ✅ Casos automatizados

### UI (`tests/test_login.py`)

| Test | Tipo | Qué valida |
|---|---|---|
| `test_login_exitoso` | Positivo | Login con usuario válido redirige a la página de productos |
| `test_login_fallido[usuario_bloqueado]` | Negativo | Usuario bloqueado muestra el mensaje de error correspondiente |
| `test_login_fallido[password_incorrecta]` | Negativo | Credenciales inválidas no permiten el acceso |
| `test_login_fallido[usuario_vacio]` | Negativo | Validación de campo obligatorio: usuario |
| `test_login_fallido[password_vacia]` | Negativo | Validación de campo obligatorio: contraseña |

Los casos negativos usan `@pytest.mark.parametrize`: un único test ejecutado con distintos conjuntos de datos (técnica de partición de equivalencias).

### API (`tests/test_api_booking.py`)

| Test | Qué valida |
|---|---|
| `test_listar_reservas` | GET `/booking` → 200 y una lista con reservas |
| `test_consultar_reserva_creada` | GET por id de una reserva creada por fixture → 200 y esquema válido |
| `test_reserva_inexistente_devuelve_404` | GET de un id inexistente → 404 |
| `test_crear_reserva` | POST `/booking` → 200, devuelve un id y guarda los datos enviados |
| `test_actualizar_reserva_completa` | PUT con token → 200 y el cambio queda guardado (confirmado con GET) |
| `test_actualizar_reserva_parcial` | PATCH con token → 200 y los campos no enviados no cambian |
| `test_borrar_reserva` | DELETE con token → 201 y la reserva luego devuelve 404 |
| `test_actualizar_sin_token_devuelve_403` | PUT sin token → 403 |
| `test_borrar_sin_token_devuelve_403` | DELETE sin token → 403 |
| `test_auth_con_credenciales_invalidas` | POST `/auth` con clave mala → 200 con `{"reason": "Bad credentials"}` |

Las reservas que crean los tests se borran al terminar mediante una fixture con `yield`, aunque el test falle.

Es el mismo escenario que el repo [qa-automation-java](https://github.com/leonardoept/qa-automation-java) resuelve con RestAssured, ahora en Python con `requests`.

## 📁 Estructura
```
qa-automation-portfolio/
├── .github/
│   └── workflows/
│       └── tests.yml        # CI: corre pytest en cada push y PR
├── api/
│   ├── __init__.py
│   ├── booking_client.py    # cliente de la API (requests.Session)
│   └── esquemas.py          # esquemas JSON para validar respuestas
├── pages/
│   └── login_page.py        # Page Object de la pantalla de login
├── tests/
│   ├── datos.py             # datos de prueba
│   ├── test_api_booking.py  # tests de API con CRUD completo
│   └── test_login.py        # tests de UI que usan el Page Object
├── conftest.py              # fixtures y configuración compartidas
├── pytest.ini               # opciones por defecto y markers
├── requirements.txt
└── README.md
```

## ▶️ Cómo ejecutarlo
```bash
git clone https://github.com/leonardoept/qa-automation-portfolio.git
cd qa-automation-portfolio
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate

pip install -r requirements.txt
playwright install
```

### Correr por marker
Los tests están marcados por tipo. `pytest.ini` define los markers y `--strict-markers` hace fallar la corrida si se escribe mal uno.

```bash
pytest                      # todo
pytest -m ui                # solo UI
pytest -m api               # solo API
pytest -m smoke             # subconjunto rápido
pytest -m "api and smoke"   # combinación de markers
pytest tests/test_api_booking.py -v   # un archivo
```

Para ver el navegador durante la ejecución:
```bash
pytest --headed
```

### Variables de entorno (opcionales)
Los valores por defecto apuntan a los sitios públicos de práctica. Se pueden cambiar sin tocar el código:

| Variable | Default | Para qué sirve |
|---|---|---|
| `UI_BASE_URL` | `https://www.saucedemo.com` | URL base de la UI |
| `API_BASE_URL` | `https://restful-booker.herokuapp.com` | URL base de la API |
| `BOOKER_USER` / `BOOKER_PASSWORD` | `admin` / `password123` | Credenciales para obtener el token |

## 💡 Buenas prácticas aplicadas
- **Page Object Model**: localizadores y acciones de cada pantalla en `pages/`; los tests solo describen el caso y validan. Si cambia un elemento de la UI, se corrige en un solo lugar
- **Configuración centralizada**: URLs y credenciales en `conftest.py` y variables de entorno, no hardcodeadas en los tests
- **Fixtures con alcance**: el cliente y el token se crean una vez por corrida (`scope="session"`); las reservas, por test, con limpieza automática
- **Cliente de API como Page Object**: URLs, headers y timeout en `api/booking_client.py`
- **Validación de esquema**: se comprueba la forma de la respuesta (campos obligatorios, tipos, formato de fecha), no solo valores puntuales
- Localizadores estables (`data-test`, roles y placeholders) en lugar de XPath frágiles
- Validaciones positivas **y negativas** (`to_have_url` / `not_to_have_url`, códigos 403 y 404)
- Esperas automáticas de Playwright (sin `sleep`)
- Casos identificados con `ids` legibles para un reporte claro
- API: header `Accept: application/json` explícito (sin él, Restful Booker responde 418) y `timeout` en cada request
- Commits con convención (`test:`, `feat:`, `refactor:`, `docs:`, `chore:`)

## 🗺️ Próximos pasos
- [x] Page Object Model
- [x] Tests de API con `requests`
- [ ] Validaciones de datos con SQL (PostgreSQL)
- [x] Integración continua con GitHub Actions
- [ ] Reportes con Allure

## 👤 Autor
**Leonardo Pérez** – QA Engineer | Córdoba, Argentina

[LinkedIn](https://www.linkedin.com/in/leonardopereztesterqa)