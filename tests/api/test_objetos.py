"""Pruebas de API contra https://api.restful-api.dev.

Se cubren GET, POST y DELETE, un escenario de error y un flujo encadenado
en el que cada petición usa el id devuelto por la anterior.
"""

import logging
from uuid import uuid4

import pytest
import requests

from config.settings import TIMEOUT_API, URL_API

logger = logging.getLogger("framework.api")


def _url(recurso: str) -> str:
    return f"{URL_API}{recurso}"


def _crear_objeto(nombre: str) -> requests.Response:
    """POST de un objeto de prueba. El cuerpo queda registrado en el log."""
    payload = {
        "name": nombre,
        "data": {"curso": "testing automatizado", "origen": "framework"},
    }
    logger.info("POST %s | cuerpo=%s", _url("/objects"), payload)
    respuesta = requests.post(_url("/objects"), json=payload, timeout=TIMEOUT_API)
    logger.info("Respuesta POST %s | %s", respuesta.status_code, respuesta.text)
    return respuesta


def _borrar_si_existe(identificador: str | None) -> None:
    """Limpia el recurso creado para que las pruebas no dependan entre sí."""
    if not identificador:
        return
    respuesta = requests.delete(_url(f"/objects/{identificador}"), timeout=TIMEOUT_API)
    logger.info("Limpieza DELETE %s | %s", respuesta.status_code, respuesta.text)


@pytest.mark.api
def test_consultar_listado_y_detalle():
    """GET del listado y GET de un id existente: código 200 y campos obligatorios."""
    listado = requests.get(_url("/objects"), timeout=TIMEOUT_API)
    logger.info("GET /objects -> %s", listado.status_code)

    assert listado.status_code == 200
    objetos = listado.json()
    assert isinstance(objetos, list) and objetos

    primero = next(item for item in objetos if "id" in item and "name" in item)
    detalle = requests.get(_url(f"/objects/{primero['id']}"), timeout=TIMEOUT_API)
    logger.info("GET /objects/%s -> %s", primero["id"], detalle.status_code)

    assert detalle.status_code == 200
    cuerpo = detalle.json()
    assert set(cuerpo) >= {"id", "name"}
    assert cuerpo["id"] == primero["id"]
    assert cuerpo["name"] == primero["name"]


@pytest.mark.api
@pytest.mark.negativo
def test_consultar_objeto_inexistente():
    """Un id que no existe responde 404 y explica el error en JSON."""
    respuesta = requests.get(_url("/objects/id-inexistente-qa-2026"), timeout=TIMEOUT_API)
    logger.info("GET inexistente -> %s | %s", respuesta.status_code, respuesta.text)

    assert respuesta.status_code == 404
    cuerpo = respuesta.json()
    assert "error" in cuerpo
    assert "not found" in cuerpo["error"].lower()


@pytest.mark.api
def test_crear_objeto():
    """POST crea el recurso, devuelve 200 y repite los datos enviados."""
    identificador = None
    try:
        nombre = f"objeto-qa-{uuid4().hex[:8]}"
        respuesta = _crear_objeto(nombre)

        assert respuesta.status_code == 200
        cuerpo = respuesta.json()
        identificador = cuerpo["id"]
        assert cuerpo["name"] == nombre
        assert cuerpo["data"]["curso"] == "testing automatizado"
        assert cuerpo["data"]["origen"] == "framework"
        assert "createdAt" in cuerpo
    finally:
        _borrar_si_existe(identificador)


@pytest.mark.api
def test_eliminar_objeto():
    """DELETE borra un objeto recién creado y un GET posterior ya no lo encuentra."""
    creado = _crear_objeto(f"objeto-borrar-{uuid4().hex[:8]}")
    assert creado.status_code == 200
    identificador = creado.json()["id"]

    borrado = requests.delete(_url(f"/objects/{identificador}"), timeout=TIMEOUT_API)
    logger.info("DELETE /objects/%s -> %s | %s", identificador, borrado.status_code, borrado.text)

    assert borrado.status_code == 200
    assert identificador in borrado.json()["message"]
    assert "deleted" in borrado.json()["message"].lower()

    consulta = requests.get(_url(f"/objects/{identificador}"), timeout=TIMEOUT_API)
    assert consulta.status_code == 404


@pytest.mark.api
def test_flujo_crear_consultar_y_eliminar():
    """Encadena POST, GET y DELETE usando el id que devuelve la creación."""
    identificador = None
    nombre = f"objeto-flujo-{uuid4().hex[:8]}"
    try:
        creado = _crear_objeto(nombre)
        assert creado.status_code == 200
        identificador = creado.json()["id"]

        consulta = requests.get(_url(f"/objects/{identificador}"), timeout=TIMEOUT_API)
        logger.info("GET encadenado /objects/%s -> %s", identificador, consulta.status_code)
        assert consulta.status_code == 200
        assert consulta.json()["id"] == identificador
        assert consulta.json()["name"] == nombre
        assert consulta.json()["data"]["origen"] == "framework"

        borrado = requests.delete(_url(f"/objects/{identificador}"), timeout=TIMEOUT_API)
        assert borrado.status_code == 200
        identificador = None

        confirmacion = requests.get(_url(f"/objects/{creado.json()['id']}"), timeout=TIMEOUT_API)
        assert confirmacion.status_code == 404
    finally:
        _borrar_si_existe(identificador)
