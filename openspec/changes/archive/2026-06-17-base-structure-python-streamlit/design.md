## Context

El proyecto SGR se encuentra en fase de implementación inicial. Existen artefactos de especificación (spec.md) y diseño (design.md) que definen el modelo de dominio y las historias de usuario, pero no hay código ejecutable. Este cambio implementa la base técnica del sistema usando Python con Streamlit, enfocándose en el requisito RF-01 (Gestión de Proyectos de Software).

## Goals / Non-Goals

**Goals:**
- Implementar el modelo de dominio con clases Pydantic: `Proyecto`, `InsumoMultimedia`, `RequisitoExtraido`
- Crear una interfaz Streamlit funcional para el registro de proyectos (RF-01 / US-01)
- Validar que la descripción del proyecto no esté vacía (bloqueo por descripción vacía)
- Persistir proyectos en archivos JSON locales
- Manejar estados del proyecto siguiendo el enum definido

**Non-Goals:**
- Procesamiento ASR con Whisper (RF-02)
- Extracción semántica con Llama 3 (RF-03)
- Exportación IEEE 830 (RF-04)
- Interfaz para editar o eliminar proyectos (solo creación)
- Base de datos relacional (se usa JSON file-based storage)

## Decisions

| Decisión | Alternativas Consideradas | Razón |
| :--- | :--- | :--- |
| Streamlit como framework UI | Flask + HTML, PyQt | Streamlit permite desarrollo rápido con Python puro y ejecución 100% local, alineado con RNF-01 |
| Pydantic para modelos de dominio | dataclasses, attrs | Validación automática, serialización JSON nativa, tipado estricto |
| Archivos JSON como almacenamiento | SQLite, PostgreSQL | Simplicidad para MVP; no requiere setup de base de datos; fácil depuración |
| UUID como identificador de proyectos | IDs autoincrementales | Independencia de la fuente de datos; evita colisiones en almacenamiento basado en archivos |
| Un solo archivo `app.py` para UI | Múltiples páginas Streamlit | Simplicidad inicial; el proyecto es pequeño en esta fase |

## Risks / Trade-offs

- [**Estado efímero**] Streamlit re-ejecuta el script en cada interacción → mitigación: usar `st.session_state` para mantener el estado de la sesión
- [**Escalabilidad**] Almacenamiento JSON no es concurrente → mitigación: aceptable para MVP monousuario local
- [**Validación**] Pydantic atrapa errores de tipo pero no reglas de negocio complejas → mitigación: validación adicional en la capa de servicio
