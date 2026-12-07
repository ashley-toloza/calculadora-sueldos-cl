from app.schemas import (
    BoletaRequest,
    BoletaResponse,
    ComparadorRequest,
    ComparadorResponse,
    ContratoRequest,
    ContratoResponse,
    ModoCalculoBoleta,
    TipoContrato,
)


def calcular_sueldo_contrato(datos: ContratoRequest) -> ContratoResponse:
    bruto = datos.sueldo_bruto

    descuento_afp = round(bruto * (datos.porcentaje_afp / 100), 2)
    descuento_salud = round(bruto * (datos.porcentaje_salud / 100), 2)

    if not datos.incluir_seguro_cesantia:
        tasa_cesantia = 0.0
    elif datos.tipo_contrato == TipoContrato.INDEFINIDO:
        tasa_cesantia = 0.6
    else:
        tasa_cesantia = 0.0

    descuento_cesantia = round(bruto * (tasa_cesantia / 100), 2)
    total_descuentos = round(descuento_afp + descuento_salud + descuento_cesantia, 2)
    sueldo_liquido = round(bruto - total_descuentos, 2)

    return ContratoResponse(
        sueldo_bruto=round(bruto, 2),
        descuento_afp=descuento_afp,
        descuento_salud=descuento_salud,
        descuento_cesantia=descuento_cesantia,
        total_descuentos=total_descuentos,
        sueldo_liquido=sueldo_liquido,
    )


def calcular_boleta_honorarios(datos: BoletaRequest) -> BoletaResponse:
    tasa = datos.tasa_retencion
    factor_tasa = tasa / 100

    if datos.modo == ModoCalculoBoleta.BRUTO_A_LIQUIDO:
        monto_bruto = datos.monto
        monto_retencion = monto_bruto * factor_tasa
        monto_liquido = monto_bruto - monto_retencion
    else:
        factor_liquido = 1 - factor_tasa
        monto_bruto = datos.monto / factor_liquido
        monto_retencion = monto_bruto - datos.monto
        monto_liquido = datos.monto

    return BoletaResponse(
        monto_bruto=round(monto_bruto, 2),
        retencion_porcentaje=round(tasa, 2),
        monto_retencion=round(monto_retencion, 2),
        monto_liquido=round(monto_liquido, 2),
    )


def comparar_modalidades(datos: ComparadorRequest) -> ComparadorResponse:
    resultado_contrato = calcular_sueldo_contrato(datos.contrato)
    resultado_boleta = calcular_boleta_honorarios(datos.boleta)

    liquido_contrato = resultado_contrato.sueldo_liquido
    liquido_boleta = resultado_boleta.monto_liquido

    diferencia_mensual = round(liquido_contrato - liquido_boleta, 2)
    diferencia_anual = round(diferencia_mensual * 12, 2)

    return ComparadorResponse(
        liquido_mensual_contrato=liquido_contrato,
        liquido_mensual_boleta=liquido_boleta,
        diferencia_mensual_contrato_menos_boleta=diferencia_mensual,
        diferencia_anual_proyectada=diferencia_anual,
    )