## 1. Setup del Proyecto

- [x] 1.1 Crear archivo `requirements.txt` con dependencias: streamlit, pydantic
- [x] 1.2 Crear directorio `data/` para almacenamiento JSON
- [x] 1.3 Crear archivo `app.py` como punto de entrada de Streamlit
- [x] 1.4 Crear archivo `model.py` con el modelo de dominio
- [x] 1.5 Crear archivo `storage.py` con la capa de persistencia
- [ ] 1.6 Verificar que `streamlit run app.py` inicia sin errores

## 2. Modelo de Dominio (Pydantic)

- [x] 2.1 Implementar clase `Proyecto` con atributos: id (UUID), nombre (str min 3 chars), descripcion_base (str no vacío), estado (enum), fecha_creacion (datetime)
- [x] 2.2 Implementar enum `EstadoProyecto` con valores: Inicializado, Con_Audio, Procesado, Aprobado
- [x] 2.3 Implementar clase `InsumoMultimedia` con atributos: id (UUID), proyecto_id (UUID), ruta_archivo (str), formato (str restringido a .mp3/.wav), texto_transcrito (str)
- [x] 2.4 Implementar clase `RequisitoExtraido` con atributos: id (str con formato [RF-XX]/[RNF-XX]), proyecto_id (UUID), tipo (enum Funcional/No Funcional/Actor), descripcion (str), estado_revision (enum), origen_trazabilidad (str)
- [x] 2.5 Implementar enums para tipo de requisito y estado de revisión
- [x] 2.6 Agregar validadores Pydantic para cada restricción (nombre mínimo, descripción no vacía, formato de audio)

## 3. Capa de Persistencia (JSON)

- [x] 3.1 Implementar función `guardar_proyecto(proyecto: Proyecto) -> None` que serializa y escribe JSON en `data/{proyecto.id}.json`
- [x] 3.2 Implementar función `cargar_proyectos() -> list[Proyecto]` que lee todos los archivos JSON del directorio `data/`
- [x] 3.3 Implementar función `cargar_proyecto(proyecto_id: str) -> Proyecto | None` para carga individual
- [x] 3.4 Manejar errores de archivos corruptos o inexistentes con logging

## 4. Interfaz Streamlit (RF-01)

- [x] 4.1 Configurar layout de la página con título y descripción del sistema
- [x] 4.2 Implementar formulario de registro: campo nombre, campo descripción, botón "Guardar"
- [x] 4.3 Implementar validación en UI: nombre mínimo 3 caracteres, descripción no vacía
- [x] 4.4 Implementar flujo exitoso: crear proyecto, persistir, mostrar mensaje de confirmación y limpiar formulario
- [x] 4.5 Implementar bloqueo por descripción vacía con alerta visual (st.error)
- [x] 4.6 Implementar bloqueo por nombre corto con alerta visual (st.error)
- [x] 4.7 Mostrar lista de proyectos registrados con su estado y fecha de creación
- [x] 4.8 Usar `st.session_state` para manejar el estado de la sesión entre re-ejecuciones

## 5. Integración y Verificación

- [ ] 5.1 Verificar carga de proyectos existentes al iniciar la aplicación
- [ ] 5.2 Verificar persistencia correcta en archivos JSON
- [ ] 5.3 Verificar que descripción vacía bloquea la operación
- [ ] 5.4 Verificar que nombre corto (menos de 3 caracteres) bloquea la operación
- [ ] 5.5 Verificar que el proyecto se crea con UUID y estado "Inicializado"
- [ ] 5.6 Ejecutar `streamlit run app.py` y probar manualmente el flujo completo
