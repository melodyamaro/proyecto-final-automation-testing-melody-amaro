# Framework de automatización de pruebas

Proyecto final de testing automatizado. El framework ejecuta pruebas de interfaz sobre [SauceDemo](https://www.saucedemo.com/) y pruebas de API sobre [REST API](https://api.restful-api.dev/), con Page Object Model, datos externos, capturas ante fallos, log de ejecución y reporte HTML.

El nombre de repositorio que pide la consigna es:

`proyecto-final-automation-testing-[nombre-apellido]`

## Tecnologías

- Python 3.12
- Pytest
- Selenium WebDriver (Google Chrome)
- Requests
- pytest-html
- Git y GitHub Actions

## Estructura

```text
config/                 URLs, tiempos de espera y rutas
data/                   Casos de prueba en JSON (login y checkout)
pages/                  Page Objects: una clase por pantalla
tests/ui/               Pruebas de interfaz
tests/api/              Pruebas de API
utils/                  Navegador, lectura de datos y capturas
reports/                Reporte HTML y screenshots de fallos
logs/                   Bitácora de la ejecución
conftest.py             Navegador por prueba y captura automática
.github/workflows/      Ejecución en cada push o pull request
```

Las pruebas no localizan elementos ni arman las peticiones HTTP en el medio del caso: la UI vive en `pages/` y los datos, en `data/`. Sumar un caso nuevo es agregar un objeto al JSON o un test que reutilice las páginas que ya existen.

## Cobertura de la consigna

| Pedido | Dónde está |
| --- | --- |
| Al menos 5 casos de UI con flujos completos | `tests/ui/` (login, orden del catálogo, alta y baja del carrito, checkout y logout) |
| Al menos un escenario negativo | `test_inicio_sesion_rechazado` (clave inválida, usuario bloqueado y campos vacíos) |
| Datos externos y parametrización | `data/usuarios_login.json`, `data/datos_checkout.json` |
| Page Object Model | `pages/` |
| Captura al fallar, con fecha, hora y nombre del test | `utils/capturas.py` y `conftest.py` |
| Al menos 3 pruebas de API, con GET, POST y DELETE | `tests/api/test_objetos.py` |
| Validación de código HTTP y del JSON, incluido un error | mismos tests de API (200 y 404) |
| Encadenamiento de peticiones | `test_flujo_crear_consultar_y_eliminar` |
| Reporte HTML con resultado y duración, y la captura si falló | `reports/report.html` |
| Logging de los pasos | `logs/ejecucion.log` |
| GitHub Actions y reportes como artefacto | `.github/workflows/pruebas.yml` |

SauceDemo no tiene buscador. La navegación del sitio se cubre con el catálogo, el orden de productos, el carrito y el checkout.

## Instalación

Hace falta Python 3.12 (o 3.11+) y Google Chrome.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

Toda la suite, con reporte HTML y log:

```powershell
pytest
```

También se puede usar el script de Windows, que crea el entorno si todavía no existe:

```powershell
.\ejecutar_pruebas.ps1
```

Solo interfaz, solo API, o un archivo puntual:

```powershell
pytest -m ui
pytest -m api
pytest tests/ui/test_login.py
```

Para ver el navegador en lugar de correrlo en segundo plano:

```powershell
$env:HEADLESS = "false"
pytest -m ui
```

Cada prueba abre su propio navegador y lo cierra al terminar. Si una falla, las demás siguen.

## Cómo leer los resultados

- **Consola:** una línea por test, con `PASSED` o `FAILED`, y el resumen final.
- **`reports/report.html`:** se abre en el navegador. Muestra cada prueba, su estado, la duración y el error. Si una prueba de UI falló, la captura queda incrustada en el detalle. El archivo es autocontenido: se puede enviar sin la carpeta de imágenes.
- **`reports/screenshots/`:** los PNG sueltos. El nombre lleva la fecha, la hora y el test, por ejemplo `20261129_121530_test_inicio_sesion_rechazado.png`.
- **`logs/ejecucion.log`:** los pasos de cada página (abrir URL, completar un campo, click) y cada petición HTTP con su código de respuesta. Sirve para ver hasta dónde llegó un caso que falló.

## Datos de prueba

`data/usuarios_login.json` separa los ingresos válidos (`resultado: exitoso`) de los rechazados (`resultado: error`). `data/datos_checkout.json` describe compras completas: usuario, producto y datos del comprador. Para probar otra combinación alcanza con agregar un objeto a esos archivos.

Usuarios públicos de SauceDemo usados por la suite: `standard_user` y `visual_user`, ambos con clave `secret_sauce`.

## Integración continua

El workflow `.github/workflows/pruebas.yml` instala Python y Chrome, corre `pytest` en cada push o pull request y sube `reports/` y `logs/` como artefacto de la ejecución, también cuando alguna prueba falla.
