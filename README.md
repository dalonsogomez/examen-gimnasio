# Riesgo de baja de socios de un gimnasio

**Autor:** Daniel Alonso Gomez

**Asignatura:** Operación de Modelos · MUIAAp · Comillas ICAI

El simulacro utiliza datos sintéticos. FastAPI sirve el modelo de clasificación de bajas y Streamlit consulta la API protegida con la cabecera `X-API-Key`.

## Ejecutar el simulacro

Requisitos locales: `uv`, Python 3.12 y Docker con Compose.

```bash
cd backend
uv sync --locked
uv run pytest
uv run python -m gimnasio.modelo
cd ..
```

Copia `.env.example` a `.env` y sustituye el valor de ejemplo de `API_KEY` por una clave local. Desde la raíz:

```bash
docker compose up --build
```

Abre [Streamlit](http://localhost:8501) y pulsa **Calcular riesgo**. En otra terminal, desde la raíz, ejecuta `uv run --no-project python scripts/nota.py` con ambos servicios en marcha. Para detenerlos, ejecuta `docker compose down`.

- [Enunciado](ENUNCIADO.md)
- [Evidencias y resultados](evidencias/EVIDENCIAS.md)
