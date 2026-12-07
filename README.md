# Calculadora Laboral Chile (API REST + Interfaz Web)

API REST desarrollada con **FastAPI** y **Pydantic**, acompañada de una interfaz web ligera con **HTML**, **Tailwind CSS** y **JavaScript (`fetch`)**, para calcular sueldos por contrato, boletas de honorarios y comparar modalidades en Chile.

## Estructura del proyecto

- `app/schemas.py`: Modelos y reglas de validación con Pydantic.
- `app/services.py`: Lógica de cálculo de contrato, boleta y comparador.
- `app/main.py`: Rutas HTTP, servicio de archivos estáticos y configuración de FastAPI.
- `static/index.html`: Interfaz web para consumir la API.
- `tests/`: Pruebas automatizadas de *endpoints* y servicios con `pytest`.

## Puesta en marcha

1. Activar el entorno virtual:

```bash
source .venv/Scripts/activate
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Levantar el servidor:

```bash
uvicorn app.main:app --reload
```

- Interfaz web: http://127.0.0.1:8000/
- Documentación interactiva: http://127.0.0.1:8000/docs

## Pruebas automatizadas

```bash
python -m pytest -v
```
