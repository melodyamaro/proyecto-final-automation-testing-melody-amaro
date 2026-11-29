"""Navegación del catálogo, del carrito y del cierre de sesión."""

import pytest

from pages.cart_page import CartPage
from pages.login_page import LoginPage


@pytest.mark.ui
def test_ordenar_productos_por_precio_ascendente(sesion_estandar):
    """El catálogo se puede reordenar y el primer ítem pasa a ser el más barato."""
    sesion_estandar.ordenar_por("lohi")
    precios = sesion_estandar.esperar_precios_ascendentes()

    assert precios == sorted(precios)
    assert sesion_estandar.nombres_productos()[0] == "Sauce Labs Onesie"


@pytest.mark.ui
def test_agregar_producto_al_carrito(navegador, sesion_estandar):
    """Agregar un producto actualiza el contador y el contenido del carrito."""
    producto = "Sauce Labs Backpack"
    sesion_estandar.agregar_producto(producto)

    assert sesion_estandar.cantidad_en_carrito() == 1

    sesion_estandar.ir_al_carrito()
    carrito = CartPage(navegador)
    assert carrito.titulo() == "Your Cart"
    assert carrito.nombres() == [producto]


@pytest.mark.ui
def test_quitar_producto_del_carrito(navegador, sesion_estandar):
    """Un producto agregado se puede sacar y el carrito queda vacío."""
    producto = "Sauce Labs Bike Light"
    sesion_estandar.agregar_producto(producto)
    sesion_estandar.ir_al_carrito()

    carrito = CartPage(navegador)
    carrito.quitar_producto(producto)

    assert carrito.nombres() == []


@pytest.mark.ui
def test_cierre_de_sesion(navegador, sesion_estandar):
    """Logout vuelve al formulario de ingreso."""
    sesion_estandar.cerrar_sesion()

    assert LoginPage(navegador).formulario_visible()
    assert "inventory.html" not in navegador.current_url
