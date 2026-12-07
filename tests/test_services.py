from app.schemas import BoletaRequest, ComparadorRequest, ContratoRequest
from app.services import (
    calcular_boleta_honorarios,
    calcular_sueldo_contrato,
    comparar_modalidades,
)


def test_servicio_contrato_plazo_fijo_sin_cesantia_trabajador():
    entrada = ContratoRequest(
        sueldo_bruto=1000000,
        tipo_contrato="plazo_fijo",
        porcentaje_afp=10.0,
        porcentaje_salud=7.0,
        incluir_seguro_cesantia=True,
    )
    resultado = calcular_sueldo_contrato(entrada)

    assert resultado.descuento_cesantia == 0.0
    assert resultado.total_descuentos == 170000.0
    assert resultado.sueldo_liquido == 830000.0


def test_servicio_boleta_liquido_a_bruto():
    entrada = BoletaRequest(
        monto=847500,
        modo="liquido_a_bruto",
        tasa_retencion=15.25,
    )
    resultado = calcular_boleta_honorarios(entrada)

    assert round(resultado.monto_bruto, 2) == 1000000.0
    assert round(resultado.monto_retencion, 2) == 152500.0
    assert round(resultado.monto_liquido, 2) == 847500.0


def test_servicio_comparador_proyeccion_anual():
    entrada = ComparadorRequest(
        contrato=ContratoRequest(
            sueldo_bruto=1000000,
            tipo_contrato="indefinido",
            porcentaje_afp=10.0,
            porcentaje_salud=7.0,
            incluir_seguro_cesantia=True,
        ),
        boleta=BoletaRequest(
            monto=1000000,
            modo="bruto_a_liquido",
            tasa_retencion=15.25,
        ),
    )
    resultado = comparar_modalidades(entrada)

    assert resultado.liquido_mensual_contrato == 824000.0
    assert resultado.liquido_mensual_boleta == 847500.0
    assert resultado.diferencia_mensual_contrato_menos_boleta == -23500.0
    assert resultado.diferencia_anual_proyectada == -282000.0