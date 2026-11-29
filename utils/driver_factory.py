"""Creación del navegador usado por las pruebas de UI.

Selenium Manager (incluido en Selenium 4) resuelve ChromeDriver según la
versión de Google Chrome instalada, así que no hace falta versionar el driver.
"""

import logging

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.settings import ESPERA_EXPLICITA, HEADLESS, TIMEOUT_PAGINA

logger = logging.getLogger("framework.navegador")


def crear_navegador() -> webdriver.Chrome:
    """Abre Chrome listo para la suite, con o sin interfaz gráfica."""
    opciones = Options()
    if HEADLESS:
        opciones.add_argument("--headless=new")
        logger.info("Chrome se inicia en modo headless.")
    else:
        logger.info("Chrome se inicia con ventana visible.")

    # Tamaño fijo para que los localizadores y las capturas sean estables.
    opciones.add_argument("--window-size=1920,1080")
    opciones.add_argument("--disable-gpu")
    opciones.add_argument("--no-sandbox")
    opciones.add_argument("--disable-dev-shm-usage")
    opciones.add_argument("--lang=es-AR")
    opciones.add_experimental_option("excludeSwitches", ["enable-logging"])

    navegador = webdriver.Chrome(options=opciones)
    # En headless de Linux el argumento --window-size a veces no aplica.
    navegador.set_window_size(1920, 1080)
    navegador.set_page_load_timeout(TIMEOUT_PAGINA)
    # La sincronización se hace con esperas explícitas en las páginas.
    navegador.implicitly_wait(0)
    logger.info("Navegador listo. Espera explícita configurada en %ss.", ESPERA_EXPLICITA)
    return navegador
