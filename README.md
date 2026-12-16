# API de Facturación

API REST desarrollada con **FastAPI**, **Pydantic** y **SQLite** para la gestión básica de facturas (creación, consulta, búsqueda por cliente y eliminación).

## Tecnologías
- Python 3.12+
- [FastAPI](https://fastapi.tiangolo.com/)
- [uv](https://docs.astral.sh/uv/) (gestor de paquetes y entorno)
- SQLite (`sqlite3`)

## Estructura del proyecto
- `api.py`: Definición de endpoints, validación de entrada con Pydantic y manejo de errores HTTP.
- `database.py`: Capa de acceso a datos en SQLite (`facturacion.db` se crea automáticamente al iniciar).

## Cómo ejecutarlo en local

1. Clonar el repositorio e instalar dependencias:
   ```bash
   uv sync
   ```
2. Levantar el servidor de desarrollo:
   ```bash
   uv run fastapi dev api.py
   ```
3. Abrir la documentación interactiva en el navegador:
   `http://127.0.0.1:8000/docs`

## Endpoints disponibles

- `GET /` — Verifica que la API esté funcionando.
- `GET /facturas` — Lista todas las facturas registradas.
- `GET /facturas/{cliente}?exacto=false` — Busca facturas por nombre de cliente (búsqueda parcial por defecto, o exacta con `exacto=true`).
- `POST /facturas` — Crea una nueva factura (calcula automáticamente IVA 21 %, total y fecha).
- `DELETE /facturas/{factura_id}` — Elimina una factura por su ID (devuelve `404` si no existe).