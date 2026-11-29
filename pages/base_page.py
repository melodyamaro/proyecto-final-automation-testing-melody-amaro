"""Comportamiento común de todas las páginas.

Las pruebas no hablan con Selenium de forma directa: delegan en estas
acciones para que un cambio de localizador se corrija en un solo lugar.
"""

import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import ESPERA_EXPLICITA


class BasePage:
    """Envoltorio de esperas explícitas, clicks y lectura de texto."""

    def __init__(self, navegador: WebDriver) -> None:
        self.navegador = navegador
        self.espera = WebDriverWait(navegador, ESPERA_EXPLICITA)
        self.logger = logging.getLogger(f"framework.{self.__class__.__name__}")

    def abrir(self, url: str) -> None:
        self.logger.info("Abriendo %s", url)
        self.navegador.get(url)

    def esperar_visible(self, localizador: tuple):
        self.logger.info("Esperando elemento visible: %s", localizador)
        return self.espera.until(EC.visibility_of_element_located(localizador))

    def esperar_clickeable(self, localizador: tuple):
        return self.espera.until(EC.element_to_be_clickable(localizador))

    def escribir(self, localizador: tuple, texto: str) -> None:
        """Completa un input y notifica a la página, que está hecha en React.

        ``send_keys`` a veces deja el texto solo en el DOM. Al recargar el
        estado, Apellido y código postal volvían a quedar vacíos. Por eso se
        asigna el valor con el setter nativo y se disparan ``input`` y ``change``.
        """
        campo = self.esperar_clickeable(localizador)
        self.navegador.execute_script(
            """
            const campo = arguments[0];
            const valor = arguments[1];
            const descriptor = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype,
                "value"
            );
            descriptor.set.call(campo, valor);
            campo.dispatchEvent(new Event("input", { bubbles: true }));
            campo.dispatchEvent(new Event("change", { bubbles: true }));
            """,
            campo,
            texto,
        )
        if (campo.get_attribute("value") or "") != texto:
            campo.click()
            campo.send_keys(texto)
        self.logger.info("Se completó el campo %s", localizador[1])

    def click(self, localizador: tuple) -> None:
        """Hace click sin depender de las coordenadas del mouse.

        En el Chrome headless de GitHub Actions el click nativo devolvía
        éxito pero no activaba los botones de React: el carrito no sumaba,
        el menú no se abría y el checkout no avanzaba. El click por script
        dispara el mismo evento sobre el elemento ya localizado.
        """
        elemento = self.esperar_clickeable(localizador)
        self.navegador.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
            elemento,
        )
        self.navegador.execute_script("arguments[0].click();", elemento)
        self.logger.info("Click en %s", localizador[1])

    def esperar_url(self, fragmento: str) -> None:
        self.logger.info("Esperando que la URL contenga '%s'", fragmento)
        self.espera.until(EC.url_contains(fragmento))

    def texto_de(self, localizador: tuple) -> str:
        return self.esperar_visible(localizador).text.strip()

    def esta_visible(self, localizador: tuple, segundos: int | None = None) -> bool:
        """Indica si el elemento aparece dentro del tiempo indicado."""
        tiempo = ESPERA_EXPLICITA if segundos is None else segundos
        try:
            WebDriverWait(self.navegador, tiempo).until(
                EC.visibility_of_element_located(localizador)
            )
            return True
        except TimeoutException:
            return False

    def textos_de_todos(self, localizador: tuple) -> list[str]:
        self.esperar_visible(localizador)
        return [elemento.text.strip() for elemento in self.navegador.find_elements(*localizador)]
