from __future__ import annotations

import uuid
from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class EstadoProyecto(str, Enum):
    Inicializado = "Inicializado"
    Con_Audio = "Con_Audio"
    Procesado = "Procesado"
    Aprobado = "Aprobado"


class TipoRequisito(str, Enum):
    Funcional = "Funcional"
    No_Funcional = "No Funcional"
    Actor = "Actor"


class EstadoRevision(str, Enum):
    Sugerido_IA = "Sugerido_IA"
    Modificado = "Modificado"
    Aprobado = "Aprobado"


class Proyecto(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    nombre: str = Field(..., min_length=3)
    descripcion_base: str = Field(...)
    estado: EstadoProyecto = EstadoProyecto.Inicializado
    fecha_creacion: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @field_validator("descripcion_base")
    @classmethod
    def descripcion_no_vacia(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("La descripción base no puede estar vacía")
        return v.strip()


class InsumoMultimedia(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    proyecto_id: str = Field(...)
    ruta_archivo: str = Field(...)
    formato: str = Field(...)
    texto_transcrito: str = ""

    @field_validator("formato")
    @classmethod
    def formato_valido(cls, v: str) -> str:
        if v.lower() not in [".mp3", ".wav"]:
            raise ValueError("Formato no admitido. Solo .mp3 y .wav")
        return v.lower()


class RequisitoExtraido(BaseModel):
    id: str = Field(...)
    proyecto_id: str = Field(...)
    tipo: TipoRequisito = Field(...)
    descripcion: str = Field(...)
    estado_revision: EstadoRevision = EstadoRevision.Sugerido_IA
    origen_trazabilidad: str = Field(...)
