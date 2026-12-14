# API de Facturación

API REST desarrollada en Python con **FastAPI** y validación de datos mediante **Pydantic**, con persistencia local en archivos JSON y CSV.

## Funcionalidades

- Consulta de facturas por cliente (`GET /facturas/{cliente}`) con manejo de errores HTTP (`404` cuando el cliente no existe).
- Registro y persistencia de datos en `facturas.json` y `facturas.csv`.
- Documentación interactiva automática vía Swagger UI en `/docs`.

## Requisitos

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Cómo ejecutarlo localmente

1. Clonar el repositorio y entrar a la carpeta del proyecto:
   ```bash
   git clone https://github.com/reyfernandomartin/api-facturacion.git
   cd api-facturacion
   ```

2. Crear el entorno virtual e instalar dependencias:
   ```bash
   uv sync
   ```

3. Levantar el servidor de desarrollo:
   ```bash
   uv run fastapi dev api.py
   ```

4. Abrir en el navegador `localhost:8000/docs` para probar los endpoints.