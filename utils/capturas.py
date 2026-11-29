"""Capturas de pantalla con nombre descriptivo para depurar fallos."""

import logging
import re
from datetime import datetime
from pathlib import Path

from config.settings import DIR_CAPTURAS

logger = logging.getLogger("framework.capturas")


def guardar_captura(navegador, nombre_prueba: str) -> Path:
    """Guarda un PNG con fecha, hora y nombre del test.

    Ejemplo: ``20261129_121530_test_inicio_sesion_rechazado.png``.
    """
    DIR_CAPTURAS.mkdir(parents=True, exist_ok=True)
    nombre_seguro = re.sub(r"[^\w\-]+", "_", nombre_prueba).strip("_")[:90]
    marca = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = DIR_CAPTURAS / f"{marca}_{nombre_seguro}.png"
    navegador.save_screenshot(str(ruta))
    logger.error("Prueba fallida. Captura guardada en %s", ruta)
    return ruta
