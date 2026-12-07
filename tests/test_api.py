from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["mensaje"] == "API Calculadora de Sueldos Chile operativa"


def test_contrato_indefinido_valido():
    payload = {
        "sueldo_bruto": 1000000,
        "tipo_contrato": "indefinido",
        "porcentaje_afp": 10.0,
        "porcentaje_salud": 7.0,
        "incluir_seguro_cesantia": True,
    }
    response = client.post("/contrato", json=payload)
    assert response.status_code == 200

    data = response.json()
    # AFP 100.000 + Salud 70.000 + Cesantía 0.6% (6.000) = 176.000 -> Líquido 824.000
    assert data["descuento_afp"] == 100000.0
    assert data["descuento_salud"] == 70000.0
    assert data["descuento_cesantia"] == 6000.0
    assert data["total_descuentos"] == 176000.0
    assert data["sueldo_liquido"] == 824000.0


def test_boleta_bruto_a_liquido_valido():
    payload = {
        "monto": 1000000,
        "modo": "bruto_a_liquido",
        "tasa_retencion": 15.25,
    }
    response = client.post("/boleta", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["monto_bruto"] == 1000000.0
    assert data["monto_retencion"] == 152500.0
    assert data["monto_liquido"] == 847500.0


def test_comparador_valido():
    payload = {
        "contrato": {
            "sueldo_bruto": 1000000,
            "tipo_contrato": "indefinido",
            "porcentaje_afp": 10.0,
            "porcentaje_salud": 7.0,
            "incluir_seguro_cesantia": True,
        },
        "boleta": {
            "monto": 1000000,
            "modo": "bruto_a_liquido",
            "tasa_retencion": 15.25,
        },
    }
    response = client.post("/comparador", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["liquido_mensual_contrato"] == 824000.0
    assert data["liquido_mensual_boleta"] == 847500.0
    assert data["diferencia_mensual_contrato_menos_boleta"] == -23500.0
    assert data["diferencia_anual_proyectada"] == -282000.0


def test_contrato_invalido_retorna_422():
    payload = {
        "sueldo_bruto": -500,
        "tipo_contrato": "indefinido",
        "porcentaje_afp": 10.0,
        "porcentaje_salud": 7.0,
        "incluir_seguro_cesantia": True,
    }
    response = client.post("/contrato", json=payload)
    assert response.status_code == 422

def test_contrato_plazo_fijo_via_api():
    payload = {
        "sueldo_bruto": 1000000,
        "tipo_contrato": "plazo_fijo",
        "porcentaje_afp": 10.0,
        "porcentaje_salud": 7.0,
        "incluir_seguro_cesantia": True,
    }
    response = client.post("/contrato", json=payload)
    assert response.status_code == 200
    assert response.json()["descuento_cesantia"] == 0.0
    assert response.json()["sueldo_liquido"] == 830000.0


def test_boleta_liquido_a_bruto_via_api():
    payload = {
        "monto": 847500,
        "modo": "liquido_a_bruto",
        "tasa_retencion": 15.25,
    }
    response = client.post("/boleta", json=payload)
    assert response.status_code == 200
    assert round(response.json()["monto_bruto"], 2) == 1000000.0