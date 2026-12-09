"""Lectura, limpieza y codificacion de los datos de socios.

Las mismas funciones se usan al ENTRENAR (sobre el CSV) y al PREDECIR (sobre
una fila que llega a la API): asi el modelo siempre recibe los datos
preparados de la misma forma.
"""
import pandas as pd

OBJETIVO = "baja"
COLUMNAS_OBLIGATORIAS = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
    OBJETIVO,
]
COLUMNAS_CON_NULOS = ["visitas_mes", "cuota_mensual"]
PLANES = {"basico": 0, "estandar": 1, "premium": 2}
SI_NO = {"no": 0, "si": 1}
# Orden exacto de columnas que recibe el modelo
VARIABLES = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
]


def cargar_datos(ruta) -> pd.DataFrame:
    datos = pd.read_csv(ruta)
    for columna in COLUMNAS_OBLIGATORIAS:
        if columna not in datos.columns:
            raise ValueError(f"Falta la columna obligatoria: {columna}")
    return datos


def normalizar_texto(valor) -> str:
    return valor.strip().lower()


def limpiar(datos: pd.DataFrame) -> pd.DataFrame:
    limpio = datos.dropna(subset=[OBJETIVO]).copy()
    for columna in COLUMNAS_CON_NULOS:
        limpio[columna] = limpio[columna].fillna(limpio[columna].median())
    for columna in ("plan", "entrenador_personal"):
        limpio[columna] = limpio[columna].apply(normalizar_texto)
    return limpio


def codificar(datos: pd.DataFrame) -> pd.DataFrame:
    codificado = datos.copy()
    codificado["plan"] = codificado["plan"].replace(PLANES).astype(int)
    codificado["entrenador_personal"] = codificado["entrenador_personal"].replace(SI_NO).astype(int)
    return codificado[VARIABLES]
