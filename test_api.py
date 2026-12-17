from fastapi.testclient import TestClient
import api

client = TestClient(api.app)


def test_raiz():
    respuesta = client.get("/")
    assert respuesta.status_code == 200


def test_eliminar_factura_inexistente():
    respuesta = client.delete("/facturas/999999")
    assert respuesta.status_code == 404

def test_ciclo_completo_factura():
    # 1. Crear factura (POST)
    respuesta_post = client.post(
        "/facturas",
        json={"cliente": "Cliente Test Pytest", "subtotal": 1000.0},
    )
    assert respuesta_post.status_code == 200
    datos = respuesta_post.json()
    factura_id = datos["id"]
    assert datos["iva"] == 210.0
    assert datos["total"] == 1210.0

    # 2. Buscar por cliente (GET)
    respuesta_get = client.get("/facturas/Cliente Test Pytest")
    assert respuesta_get.status_code == 200
    assert any(f["id"] == factura_id for f in respuesta_get.json())

    # 3. Limpiar la factura de prueba (DELETE)
    respuesta_del = client.delete(f"/facturas/{factura_id}")
    assert respuesta_del.status_code == 200    