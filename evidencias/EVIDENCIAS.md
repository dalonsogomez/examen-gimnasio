# Evidencias del despliegue

## 1. Contenedores en marcha

```bash
docker compose ps
```

```
NAME                            IMAGE                         COMMAND                  SERVICE    CREATED         STATUS         PORTS
gimnasio-simulacro-backend-1    gimnasio-simulacro-backend    "uv run --no-dev uvi…"   backend    4 seconds ago   Up 3 seconds   0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp
gimnasio-simulacro-frontend-1   gimnasio-simulacro-frontend   "uv run --no-dev str…"   frontend   4 seconds ago   Up 3 seconds   0.0.0.0:8501->8501/tcp, [::]:8501->8501/tcp
```

Captura de la repetición aislada de Compose en `18000` y `18501`, con la comprobación de red desde el frontend.

![Servicios de Docker Compose y conexión interna](docker-compose.png)

## 2. Backend vivo

```bash
curl -s http://localhost:8000/health
```

```
{"status":"ok"}
```

Captura del arranque independiente del backend y de la petición de salud en el puerto de prueba `18001`.

![Construcción y arranque independiente del backend](docker-backend.png)

## 3. Predicción desde otra terminal, con la clave

```bash
curl -s -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -H "X-API-Key: <TU_CLAVE>" \
  -d '{"edad": 35, "meses_antiguedad": 12, "visitas_mes": 6, "plan": "estandar", "cuota_mensual": 42.0, "entrenador_personal": "no", "quejas_ultimo_anio": 0}'
```

```
HTTP/1.1 200 OK
date: Wed, 09 Dec 2026 16:50:32 GMT
server: uvicorn
content-length: 69
content-type: application/json

{"probabilidad_baja":0.6054,"riesgo":"alto","version_modelo":"1.0.0"}
```

## 4. La misma petición sin clave

```bash
curl -s -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"edad": 35, "meses_antiguedad": 12, "visitas_mes": 6, "plan": "estandar", "cuota_mensual": 42.0, "entrenador_personal": "no", "quejas_ultimo_anio": 0}'
```

```
HTTP/1.1 401 Unauthorized
date: Wed, 09 Dec 2026 16:50:32 GMT
server: uvicorn
content-length: 42
content-type: application/json

{"detail":"API key incorrecta o ausente."}
```

Captura de la repetición aislada de las peticiones HTTP en `18000` y `18501`. Se ven las respuestas con y sin clave.

![Comprobaciones HTTP con curl](docker-http.png)

## 5. Frontend conectado

Predicción del mismo socio en `http://localhost:8501`. Streamlit redondea el 60,54 % devuelto por la API al 61 %.

![Resultado de la predicción en Streamlit](frontend.png)

## 6. Comprobaciones automáticas

```bash
uv run --no-project python scripts/nota.py
```

Extracto de la salida de la ejecución original.

```text
Ejecutando tests del backend...

Bloque                         Tests
A - Proyecto y entorno           5/5 tests
B - Datos y preprocesado       13/13 tests
C - Contrato, modelo y API     33/33 tests

D - Despliegue con Docker Compose
  [x] Backend en contenedor responde en :8000/health.
  [x] POST /predict: 200 con la clave de .env y 401 sin ella.
  [x] Frontend en contenedor responde en :8501.
  [x] El frontend llega al backend por la red de compose.
```
