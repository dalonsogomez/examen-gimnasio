"""Contratos de entrada y salida de la API."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class SocioEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    edad: int = Field(ge=16, le=90)
    meses_antiguedad: int = Field(ge=0, le=240)
    visitas_mes: int = Field(ge=0, le=31)
    plan: Literal["basico", "estandar", "premium"]
    cuota_mensual: float = Field(gt=0, le=200)
    entrenador_personal: Literal["si", "no"]
    quejas_ultimo_anio: int = Field(ge=0, le=20)

    @model_validator(mode="after")
    def validar_entrenador(self) -> "SocioEntrada":
        if self.plan == "basico" and self.entrenador_personal == "si":
            raise ValueError("El plan básico no admite entrenador personal.")
        return self


class PrediccionSalida(BaseModel):
    probabilidad_baja: float = Field(ge=0, le=1)
    riesgo: Literal["bajo", "medio", "alto"]
    version_modelo: str
