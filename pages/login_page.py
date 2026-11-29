"""Pantalla de inicio de sesión de SauceDemo."""

from selenium.webdriver.common.by import By

from config.settings import URL_BASE
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Acciones del formulario de login."""

    USUARIO = (By.ID, "user-name")
    CLAVE = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def cargar(self) -> "LoginPage":
        self.abrir(URL_BASE)
        self.esperar_visible(self.BOTON_LOGIN)
        return self

    def iniciar_sesion(self, usuario: str, clave: str) -> None:
        self.logger.info("Intentando iniciar sesión con el usuario '%s'", usuario or "<vacío>")
        self.escribir(self.USUARIO, usuario)
        self.escribir(self.CLAVE, clave)
        self.click(self.BOTON_LOGIN)

    def mensaje_de_error(self) -> str:
        return self.texto_de(self.MENSAJE_ERROR)

    def formulario_visible(self) -> bool:
        return self.esta_visible(self.BOTON_LOGIN)
