from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_estado_api():
    """La ruta raiz debe confirmar que la API esta funcionando."""
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert respuesta.json()["status"] == "ok"


def test_login_exitoso():
    """Con credenciales correctas, el login debe devolver un token."""
    respuesta = client.post(
        "/auth/login",
        json={"email": "admin@analytics.com", "password": "admin1234"},
    )
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert "access_token" in datos
    assert datos["usuario"] == "Administrador"


def test_login_fallido():
    """Con contraseña incorrecta, debe rechazar con 401."""
    respuesta = client.post(
        "/auth/login",
        json={"email": "admin@analytics.com", "password": "clave_incorrecta"},
    )
    assert respuesta.status_code == 401


def test_kpis_publico():
    """El endpoint de KPIs no requiere autenticacion."""
    respuesta = client.get("/analytics/kpis")
    assert respuesta.status_code == 200
    assert "ventas_totales" in respuesta.json()


def test_endpoint_protegido_sin_token():
    """Sin token, el endpoint de top-clientes debe rechazar la peticion."""
    respuesta = client.get("/analytics/top-clientes")
    assert respuesta.status_code == 401 or respuesta.status_code == 403


def test_endpoint_protegido_con_token():
    """Con un token valido, el endpoint de top-clientes debe responder 200."""
    login = client.post(
        "/auth/login",
        json={"email": "admin@analytics.com", "password": "admin1234"},
    )
    token = login.json()["access_token"]

    respuesta = client.get(
        "/analytics/top-clientes",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert respuesta.status_code == 200
    assert isinstance(respuesta.json(), list)