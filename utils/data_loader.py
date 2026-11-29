"""Carga de datos de prueba desde archivos JSON externos.

Las pruebas no hardcodean usuarios ni datos de checkout: leen estos archivos
para poder sumar escenarios nuevos sin tocar la lógica de los tests.
"""

import json

from config.settings import DIR_DATOS


def cargar_json(nombre_archivo: str) -> list[dict]:
    """Lee una lista de casos desde ``data/<nombre_archivo>``."""
    ruta = DIR_DATOS / nombre_archivo
    with ruta.open(encoding="utf-8") as archivo:
        datos = json.load(archivo)

    if not isinstance(datos, list) or not datos:
        raise ValueError(f"{ruta.name} debe contener una lista de casos no vacía.")
    return datos


def casos_login(resultado: str) -> list[dict]:
    """Devuelve solo los usuarios cuyo resultado esperado es el indicado."""
    return [caso for caso in cargar_json("usuarios_login.json") if caso["resultado"] == resultado]


def casos_checkout() -> list[dict]:
    """Devuelve los conjuntos de datos del flujo de compra."""
    return cargar_json("datos_checkout.json")
