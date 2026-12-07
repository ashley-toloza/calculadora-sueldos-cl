from enum import Enum
from pydantic import BaseModel, Field


class TipoContrato(str, Enum):
    INDEFINIDO = "indefinido"
    PLAZO_FIJO = "plazo_fijo"


class ModoCalculoBoleta(str, Enum):
    BRUTO_A_LIQUIDO = "bruto_a_liquido"
    LIQUIDO_A_BRUTO = "liquido_a_bruto"


class ContratoRequest(BaseModel):
    sueldo_bruto: float = Field(..., gt=0, description="Sueldo bruto mensual en CLP")
    tipo_contrato: TipoContrato = Field(
        default=TipoContrato.INDEFINIDO,
        description="Tipo de contrato laboral",
    )
    porcentaje_afp: float = Field(
        default=10.0,
        ge=0,
        le=30,
        description="Porcentaje de descuento AFP (ej. 10.0 a 11.5)",
    )
    porcentaje_salud: float = Field(
        default=7.0,
        ge=7.0,
        le=50,
        description="Porcentaje de salud legal o plan pactado (mínimo legal 7.0%)",
    )
    incluir_seguro_cesantia: bool = Field(
        default=True,
        description="Aplica descuento de seguro de cesantía del trabajador según contrato",
    )


class ContratoResponse(BaseModel):
    sueldo_bruto: float
    descuento_afp: float
    descuento_salud: float
    descuento_cesantia: float
    total_descuentos: float
    sueldo_liquido: float

class BoletaRequest(BaseModel):
    monto: float = Field(..., gt=0, description="Monto de referencia en CLP")
    modo: ModoCalculoBoleta = Field(
        default=ModoCalculoBoleta.BRUTO_A_LIQUIDO,
        description="Define si el monto ingresado es bruto o líquido",
    )
    tasa_retencion: float = Field(
        default=15.25,
        ge=0,
        le=50,
        description="Porcentaje de retención legal vigente (15.25% en 2026)",
    )


class BoletaResponse(BaseModel):
    monto_bruto: float
    retencion_porcentaje: float
    monto_retencion: float
    monto_liquido: float


class ComparadorRequest(BaseModel):
    contrato: ContratoRequest
    boleta: BoletaRequest


class ComparadorResponse(BaseModel):
    liquido_mensual_contrato: float
    liquido_mensual_boleta: float
    diferencia_mensual_contrato_menos_boleta: float
    diferencia_anual_proyectada: float