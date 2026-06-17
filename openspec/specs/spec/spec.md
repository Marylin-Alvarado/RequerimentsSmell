# ESPECIFICACIÓN FORMAL DE REQUISITOS - SISTEMA DE GENERACIÓN DE REQUISITOS (SGR)

## Generalidades del Proyecto
* **Nombre del Proyecto:** Sistema Inteligente para la Generación Automática de Requisitos Técnicos a partir de Transcripciones de Voz (SGR)
* **Ciclo Académico:** 7mo Ciclo "A" - Carrera de Computación
* **Metodología:** Desarrollo Dirigido por Especificaciones (Spec-Driven Development - SDD)

## Purpose
Desarrollar una solución local basada en Streamlit, Whisper y Llama 3 para la interpretación automatizada de archivos de audio de reuniones de ingeniería de software, permitiendo el refinamiento humano de requisitos bajo estándares formales.

## Requirements

### Requirement: [RF-01] Gestión de Proyectos de Software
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

### Requirement: [RF-02] Procesamiento ASR de Insumos de Voz
El sistema SHALL ejecutar la conversión de voz a texto de manera local.

#### Scenario: Transcripción con Whisper
- **WHEN** El analista carga un archivo de audio con extensión válida .mp3 o .wav.
- **THEN** El sistema SHALL invocar el motor Whisper local y extraer el texto plano de la reunión.

### Requirement: [RF-03] Extracción y Clasificación Semántica con LLM
El sistema SHALL segmentar las necesidades en Requisitos Funcionales y No Funcionales.

#### Scenario: Clasificación automática usando Llama 3
- **WHEN** El estado del proyecto cambia a "Texto_Transcrito_Disponible".
- **THEN** El sistema SHALL procesar el texto con Llama 3 (vía Ollama) y cargar los requisitos sugeridos en un panel interactivo CRUD.

### Requirement: [RF-04] Exportación Estructurada IEEE 830
El sistema SHALL compilar el documento final de Especificación de Requisitos de Software (ERS).

#### Scenario: Compilación de requisitos aprobados
- **WHEN** El analista presiona el botón "Exportar".
- **THEN** El sistema SHALL compilar un archivo .pdf o .docx bajo la norma IEEE 830 incluyendo únicamente los requisitos con estado "Aprobado".

## Restricciones Técnicas
* **RNF-01 (Privacidad):** Todo el procesamiento de datos SHALL realizarse estrictamente de forma local (Offline).
