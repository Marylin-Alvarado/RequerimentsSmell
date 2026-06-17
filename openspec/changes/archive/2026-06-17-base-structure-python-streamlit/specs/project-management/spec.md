## ADDED Requirements

### Requirement: Gestión de Proyectos de Software
El sistema SHALL inicializar y registrar un nuevo proyecto en el almacenamiento local con validación de entrada.

#### Scenario: Registro exitoso de proyecto
- **WHEN** El analista ingresa un nombre (mín. 3 caracteres) y una descripción técnica base válida (no vacía) y presiona "Guardar"
- **THEN** El sistema SHALL generar un UUID, asignar estado "Inicializado", persistir en JSON con validación Pydantic, y mostrar confirmación en la interfaz

#### Scenario: Bloqueo por nombre corto
- **WHEN** El analista ingresa un nombre con menos de 3 caracteres
- **THEN** El sistema SHALL mostrar un mensaje de error y suspender la creación

#### Scenario: Bloqueo por descripción vacía
- **WHEN** El analista intenta registrar un proyecto dejando la descripción técnica base vacía
- **THEN** El sistema SHALL suspender la creación para mitigar futuras alucinaciones del modelo y desplegar una alerta visual de error

### Requirement: Persistencia Local de Proyectos
El sistema SHALL almacenar y recuperar proyectos desde el sistema de archivos local en formato JSON.

#### Scenario: Almacenamiento en archivo JSON
- **WHEN** El sistema crea un nuevo proyecto exitosamente
- **THEN** El sistema SHALL escribir un archivo `.json` en `data/` con los datos del proyecto serializados

#### Scenario: Carga de proyectos existentes
- **WHEN** La aplicación Streamlit se inicia
- **THEN** El sistema SHALL cargar todos los proyectos existentes desde el directorio `data/` y mostrarlos en la interfaz
