"""Datos del comprador, resumen y confirmación del pedido."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Completa el checkout de SauceDemo en sus dos pasos."""

    NOMBRE = (By.ID, "first-name")
    APELLIDO = (By.ID, "last-name")
    CODIGO_POSTAL = (By.ID, "postal-code")
    CONTINUAR = (By.ID, "continue")
    FINALIZAR = (By.ID, "finish")
    MENSAJE_FINAL = (By.CSS_SELECTOR, "[data-test='complete-header']")
    NOMBRES = (By.CSS_SELECTOR, ".inventory_item_name")

    def completar_datos(self, nombre: str, apellido: str, codigo_postal: str) -> None:
        self.logger.info("Completando checkout para %s %s", nombre, apellido)
        self.escribir(self.NOMBRE, nombre)
        self.escribir(self.APELLIDO, apellido)
        self.escribir(self.CODIGO_POSTAL, codigo_postal)
        self.click(self.CONTINUAR)
        self.esperar_url("checkout-step-two.html")

    def productos_en_resumen(self) -> list[str]:
        return self.textos_de_todos(self.NOMBRES)

    def finalizar_compra(self) -> None:
        self.click(self.FINALIZAR)
        self.esperar_url("checkout-complete.html")

    def mensaje_de_confirmacion(self) -> str:
        return self.texto_de(self.MENSAJE_FINAL)
