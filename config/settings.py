"""Rutas, URLs y tiempos de espera compartidos por toda la suite.

Los valores se pueden sobreescribir con variables de entorno para ejecutar
la misma suite en local o en GitHub Actions sin modificar el código.
"""

import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR_DATOS = RAIZ / "data"
DIR_REPORTES = RAIZ / "reports"
DIR_CAPTURAS = DIR_REPORTES / "screenshots"
DIR_LOGS = RAIZ / "logs"

# Sitio demo usado en las pruebas de interfaz.
URL_BASE = os.getenv("BASE_URL", "https://www.saucedemo.com/")

# API pública usada en las pruebas de servicios.
# Permite crear, consultar y borrar recursos reales, así el encadenamiento
# de peticiones se puede comprobar de punta a punta.
URL_API = os.getenv("API_BASE_URL", "https://api.restful-api.dev")

# En CI el navegador corre sin ventana. En local se puede ver con HEADLESS=false.
HEADLESS = os.getenv("HEADLESS", "true").lower() in {"1", "true", "yes", "si", "sí"}

# Espera explícita máxima para cada elemento. Evita esperas fijas con sleep.
ESPERA_EXPLICITA = int(os.getenv("EXPLICIT_WAIT", "20"))
TIMEOUT_PAGINA = int(os.getenv("PAGE_LOAD_TIMEOUT", "40"))
TIMEOUT_API = int(os.getenv("API_TIMEOUT", "20"))
