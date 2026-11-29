"""Inicio de sesión: camino feliz y escenarios negativos, ambos con datos externos."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import casos_login


@pytest.mark.ui
@pytest.mark.parametrize("caso", casos_login("exitoso"), ids=lambda caso: caso["id"])
def test_inicio_sesion_exitoso(navegador, caso):
    """Un usuario válido entra al catálogo de productos."""
    LoginPage(navegador).cargar().iniciar_sesion(caso["usuario"], caso["clave"])

    inventario = InventoryPage(navegador)
    assert inventario.titulo() == "Products"
    assert "inventory.html" in navegador.current_url


@pytest.mark.ui
@pytest.mark.negativo
@pytest.mark.parametrize("caso", casos_login("error"), ids=lambda caso: caso["id"])
def test_inicio_sesion_rechazado(navegador, caso):
    """Credenciales inválidas, usuario bloqueado o campos vacíos no entran al sitio."""
    login = LoginPage(navegador).cargar()
    login.iniciar_sesion(caso["usuario"], caso["clave"])

    assert caso["mensaje"] in login.mensaje_de_error()
    assert "inventory.html" not in navegador.current_url
    assert login.formulario_visible()
