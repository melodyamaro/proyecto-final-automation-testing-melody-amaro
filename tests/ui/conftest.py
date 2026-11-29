"""Fixtures exclusivas de las pruebas de interfaz."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def sesion_estandar(navegador) -> InventoryPage:
    """Deja el navegador ya autenticado con el usuario estándar de SauceDemo."""
    LoginPage(navegador).cargar().iniciar_sesion("standard_user", "secret_sauce")
    inventario = InventoryPage(navegador)
    assert inventario.titulo() == "Products"
    return inventario
