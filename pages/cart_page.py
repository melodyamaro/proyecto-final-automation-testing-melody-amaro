"""Pantalla del carrito de compras."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class CartPage(BasePage):
    """Consulta y edición de los productos elegidos."""

    TITULO = (By.CSS_SELECTOR, "[data-test='title']")
    # Acotado al carrito: el mismo class también existe en el catálogo.
    NOMBRES = (By.CSS_SELECTOR, "#cart_contents_container .inventory_item_name")
    CHECKOUT = (By.ID, "checkout")

    def titulo(self) -> str:
        return self.texto_de(self.TITULO)

    def nombres(self) -> list[str]:
        self.esperar_url("cart.html")
        self.esperar_visible(self.TITULO)
        return [elemento.text.strip() for elemento in self.navegador.find_elements(*self.NOMBRES)]

    def quitar_producto(self, nombre_producto: str) -> None:
        identificador = f"remove-{InventoryPage._slug(nombre_producto)}"
        self.click((By.ID, identificador))
        self.espera.until(
            lambda navegador: nombre_producto
            not in [elemento.text.strip() for elemento in navegador.find_elements(*self.NOMBRES)]
        )
        self.logger.info("Producto quitado del carrito: %s", nombre_producto)

    def continuar_al_checkout(self) -> None:
        self.click(self.CHECKOUT)
        self.esperar_url("checkout-step-one.html")
