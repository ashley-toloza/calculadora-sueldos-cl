from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.schemas import (
    BoletaRequest,
    BoletaResponse,
    ComparadorRequest,
    ComparadorResponse,
    ContratoRequest,
    ContratoResponse,
)
from app.services import (
    calcular_boleta_honorarios,
    calcular_sueldo_contrato,
    comparar_modalidades,
)

app = FastAPI(
    title="Calculadora de Sueldo Líquido y Boletas de Honorarios (Chile)",
    description="API REST para calcular sueldo líquido por contrato, boletas de honorarios y comparar ambas modalidades.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", include_in_schema=False)
def interfaz_web():
    return FileResponse("static/index.html")


@app.get("/health")
def health_check():
    return {
        "mensaje": "API Calculadora de Sueldos Chile operativa",
        "documentacion": "/docs",
    }


@app.post("/contrato", response_model=ContratoResponse)
def post_calcular_contrato(datos: ContratoRequest) -> ContratoResponse:
    return calcular_sueldo_contrato(datos)


@app.post("/boleta", response_model=BoletaResponse)
def post_calcular_boleta(datos: BoletaRequest) -> BoletaResponse:
    return calcular_boleta_honorarios(datos)


@app.post("/comparador", response_model=ComparadorResponse)
def post_comparar_modalidades(datos: ComparadorRequest) -> ComparadorResponse:
    return comparar_modalidades(datos)