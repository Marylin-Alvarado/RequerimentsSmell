## Why

El proyecto SGR (Sistema de Generación de Requisitos) necesita una base de código funcional en Python y Streamlit que implemente el modelo de dominio y las historias de usuario definidas en la especificación. Actualmente solo existen artefactos de especificación y diseño; no hay código ejecutable. Este cambio sienta las bases técnicas del proyecto.

## What Changes

- Crear la estructura base del proyecto Python con Streamlit (`app.py`)
- Implementar el modelo de dominio (clases `Proyecto`, `InsumoMultimedia`, `RequisitoExtraido`) con validación Pydantic
- Implementar la interfaz de Streamlit para RF-01 (Registro de Proyectos) con las US-01 (campos válidos y descripción vacía)
- Persistencia local en archivos JSON
- No incluye procesamiento ASR (RF-02), extracción semántica con LLM (RF-03) ni exportación IEEE 830 (RF-04)

## Capabilities

### New Capabilities
- `project-management`: Gestión de proyectos de software — inicialización y registro de proyectos con nombre, descripción base y estado, incluyendo validación Pydantic y persistencia JSON local.

### Modified Capabilities
<!-- Ninguna — es la primera implementación del proyecto -->

## Impact

- Nuevo archivo `app.py` (punto de entrada Streamlit)
- Nuevo archivo `model.py` (modelo de dominio con Pydantic)
- Nuevo archivo `storage.py` (persistencia JSON local)
- Nuevo directorio `data/` (almacenamiento de archivos JSON)
- Dependencias: `streamlit`, `pydantic`
- El proyecto se ejecutará 100% local (offline)
