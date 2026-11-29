"""Catálogo de productos luego de un login válido."""

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Navegación del inventario: orden, carrito y cierre de sesión."""

    TITULO = (By.CSS_SELECTOR, "[data-test='title']")
    ORDEN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    NOMBRES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRECIOS = (By.CSS_SELECTOR, ".inventory_item_price")
    CARRITO = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    BADGE_CARRITO = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    def titulo(self) -> str:
        return self.texto_de(self.TITULO)

    def agregar_producto(self, nombre_producto: str) -> None:
        """Agrega un producto y espera a que el botón pase a 'Remove'."""
        slug = self._slug(nombre_producto)
        self.click((By.ID, f"add-to-cart-{slug}"))
        self.esperar_visible((By.ID, f"remove-{slug}"))
        self.logger.info("Producto agregado al carrito: %s", nombre_producto)

    def cantidad_en_carrito(self) -> int:
        if not self.esta_visible(self.BADGE_CARRITO, segundos=5):
            return 0
        return int(self.texto_de(self.BADGE_CARRITO))

    def ordenar_por(self, valor: str) -> None:
        """Ordena el catálogo. ``lohi`` es precio de menor a mayor."""
        self.logger.info("Ordenando el catálogo por '%s'", valor)
        selector = Select(self.esperar_visible(self.ORDEN))
        selector.select_by_value(valor)

    def esperar_precios_ascendentes(self) -> list[float]:
        """Espera a que el listado se vuelva a dibujar ya ordenado por precio."""

        def ya_ordenado(_navegador) -> list[float] | bool:
            try:
                valores = self.precios()
            except (StaleElementReferenceException, ValueError):
                return False
            if len(valores) < 2 or valores != sorted(valores) or valores[0] >= valores[-1]:
                return False
            return valores

        return self.espera.until(ya_ordenado)

    def precios(self) -> list[float]:
        """Lee los precios visibles. No espera adentro para poder usarse en un sondeo."""
        valores = []
        for elemento in self.navegador.find_elements(*self.PRECIOS):
            texto = elemento.text.replace("$", "").strip()
            if texto:
                valores.append(float(texto))
        return valores

    def nombres_productos(self) -> list[str]:
        return self.textos_de_todos(self.NOMBRES)

    def ir_al_carrito(self) -> None:
        self.click(self.CARRITO)
        self.esperar_url("cart.html")

    def cerrar_sesion(self) -> None:
        self.logger.info("Cerrando la sesión desde el menú lateral.")
        self.click(self.MENU)
        self.click(self.LOGOUT)
        self.esperar_visible((By.ID, "login-button"))

    @staticmethod
    def _slug(nombre_producto: str) -> str:
        return nombre_producto.lower().replace(" ", "-")
