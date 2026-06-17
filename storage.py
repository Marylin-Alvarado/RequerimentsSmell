from __future__ import annotations

import json
import logging
import os
from typing import Optional

from model import Proyecto

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def _proyecto_path(proyecto_id: str) -> str:
    return os.path.join(DATA_DIR, f"{proyecto_id}.json")


def guardar_proyecto(proyecto: Proyecto) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    path = _proyecto_path(proyecto.id)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(proyecto.model_dump(mode="json"), f, ensure_ascii=False, indent=2)
    logger.info("Proyecto guardado: %s", proyecto.id)


def cargar_proyectos() -> list[Proyecto]:
    proyectos: list[Proyecto] = []
    if not os.path.isdir(DATA_DIR):
        return proyectos
    for filename in os.listdir(DATA_DIR):
        if not filename.endswith(".json"):
            continue
        proyecto_id = filename[:-5]
        proyecto = cargar_proyecto(proyecto_id)
        if proyecto is not None:
            proyectos.append(proyecto)
    return proyectos


def cargar_proyecto(proyecto_id: str) -> Optional[Proyecto]:
    path = _proyecto_path(proyecto_id)
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return Proyecto(**data)
    except FileNotFoundError:
        logger.warning("Archivo no encontrado: %s", path)
        return None
    except (json.JSONDecodeError, ValueError) as e:
        logger.error("Error al cargar proyecto %s: %s", proyecto_id, e)
        return None
