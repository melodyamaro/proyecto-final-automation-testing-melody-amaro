"""Flujo completo de compra, parametrizado con datos de un archivo JSON."""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import casos_checkout


@pytest.mark.ui
@pytest.mark.parametrize("caso", casos_checkout(), ids=lambda caso: caso["id"])
def test_flujo_completo_de_checkout(navegador, caso):
    """Login, alta en el carrito, datos del comprador y confirmación del pedido."""
    LoginPage(navegador).cargar().iniciar_sesion(caso["usuario"], caso["clave"])

    inventario = InventoryPage(navegador)
    inventario.agregar_producto(caso["producto"])
    inventario.ir_al_carrito()

    carrito = CartPage(navegador)
    assert caso["producto"] in carrito.nombres()
    carrito.continuar_al_checkout()

    checkout = CheckoutPage(navegador)
    checkout.completar_datos(caso["nombre"], caso["apellido"], caso["codigo_postal"])
    assert caso["producto"] in checkout.productos_en_resumen()

    checkout.finalizar_compra()
    assert checkout.mensaje_de_confirmacion() == "Thank you for your order!"
    assert "checkout-complete" in navegador.current_url
