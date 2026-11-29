"""Fixtures de navegador y adjunto de capturas al reporte HTML.

Cada prueba de UI recibe su propio Chrome y lo cierra al terminar, de modo
que el fallo de un caso no deja sesión abierta para el siguiente.
"""

import base64
import logging

import pytest

from config.settings import DIR_CAPTURAS, DIR_LOGS, DIR_REPORTES
from utils.capturas import guardar_captura
from utils.driver_factory import crear_navegador

logger = logging.getLogger("framework")


def pytest_configure(config: pytest.Config) -> None:
    """Crea las carpetas de salida antes de que Pytest escriba el reporte."""
    DIR_REPORTES.mkdir(parents=True, exist_ok=True)
    DIR_CAPTURAS.mkdir(parents=True, exist_ok=True)
    DIR_LOGS.mkdir(parents=True, exist_ok=True)


@pytest.fixture
def navegador():
    """Entrega un navegador limpio y lo cierra aunque la prueba falle."""
    driver = crear_navegador()
    yield driver
    logger.info("Cerrando el navegador.")
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """Si una prueba de UI falla, guarda la pantalla y la incrusta en el HTML."""
    resultado = yield
    reporte = resultado.get_result()
    if reporte.when != "call" or not reporte.failed:
        return

    driver = item.funcargs.get("navegador")
    if driver is None:
        return

    try:
        ruta = guardar_captura(driver, item.name)
    except Exception:
        logger.exception("No se pudo guardar la captura de %s", item.name)
        return

    reporte.sections.append(("Captura de pantalla", str(ruta)))
    plugin_html = item.config.pluginmanager.getplugin("html")
    if plugin_html is None:
        return

    try:
        extras = list(getattr(reporte, "extras", []))
        # pytest-html incrusta la imagen solo si el contenido viaja en base64.
        contenido = base64.b64encode(ruta.read_bytes()).decode("ascii")
        extras.append(plugin_html.extras.image(contenido, name="Pantalla al fallar"))
        reporte.extras = extras
    except Exception:
        logger.exception("La captura se guardó, pero no se pudo adjuntar al HTML.")
