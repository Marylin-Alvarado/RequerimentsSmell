# DOCUMENTO DE DISEÑO Y MODELO DE DOMINIO - SISTEMA SGR

## 1. Modelo de Dominio (Domain Model)
Para dar cumplimiento a las especificaciones validadas en el proyecto SGR, se define la estructura lógica del sistema mediante el siguiente modelo de clases y tipos de datos:

### Clase: Proyecto (Soporte a RF-01)
* **Atributos:**
  - `id`: String (UUID único generado por el sistema)
  - `nombre`: String (Obligatorio, longitud mínima de 3 caracteres)
  - `descripcion_base`: String (Obligatorio, restricción: No SHALL estar vacío)
  - `estado`: String (Enum: ["Inicializado", "Con_Audio", "Procesado", "Aprobado"])
  - `fecha_creacion`: DateTime

### Clase: InsumoMultimedia (Soporte a RF-02)
* **Atributos:**
  - `id`: String (UUID)
  - `proyecto_id`: String (Relación: Pertenece a un Proyecto)
  - `ruta_archivo`: String
  - `formato`: String (Restricción: Solo valores admitidos [".mp3", ".wav"])
  - `texto_transcrito`: String (Inicialmente vacío)

### Clase: RequisitoExtraido (Soporte a RF-03 y RF-04)
* **Atributos:**
  - `id`: String (Formato código: [RF-XX] o [RNF-XX])
  - `proyecto_id`: String (Relación: Pertenece a un Proyecto)
  - `tipo`: String (Enum: ["Funcional", "No Funcional", "Actor"])
  - `descripcion`: String (Estructurado bajo sintaxis EARS con la palabra SHALL)
  - `estado_revision`: String (Enum: ["Sugerido_IA", "Modificado", "Aprobado"])
  - `origen_trazabilidad`: String (Fragmento de texto de origen)

---

## 2. Historias de Usuario (User Stories) y Criterios de Aceptación

### US-01: Registro de Proyectos SGR
**Como:** Analista de Requisitos  
**Quiero:** Registrar un nuevo proyecto con su nombre y descripción base  
**Para:** Inicializar el entorno de análisis sin riesgo de alucinaciones en los modelos de IA.

* **Criterios de Aceptación (Gherkin/EARS):**
  - **Escenario 1 (Campos válidos):** Given que el analista está en la interfaz de Streamlit, When ingresa un nombre y descripción válidos y da clic en "Guardar", Then el sistema SHALL persistir el archivo JSON y cambiar el estado del proyecto a "Inicializado".
  - **Escenario 2 (Descripción vacía):** Given que el analista deja el campo de descripción vacío, When presiona "Guardar", Then el sistema SHALL suspender la operación y desplegar una alerta visual de error.

### US-02: Extracción Semántica Local
**Como:** Analista de Requisitos  
**Quiero:** Que el sistema invoque automáticamente a Llama 3 tras la transcripción  
**Para:** Obtener una lista preliminar estructurada de requisitos funcionales y no funcionales de forma automática.

* **Criterios de Aceptación (Gherkin/EARS):**
  - **Escenario 1 (Inferencia exitosa):** Given que el proyecto pasa al estado "Texto_Transcrito_Disponible", When el orquestador local invoca a Ollama, Then el sistema SHALL poblar la base de datos local con requisitos en estado "Sugerido_IA".

---

## 3. Matriz de Coherencia y Trazabilidad (Validación)
A continuación se demuestra el mapeo biunívoco entre los artefactos para asegurar que no exista código huérfano ni omisiones en la especificación:

| ID Requisito (spec.md) | Historia de Usuario (design.md) | Componente del Modelo de Dominio | Restricción Validada |
| :--- | :--- | :--- | :--- |
| **[RF-01]** | US-01 | Clase Proyecto | `descripcion_base` != "" |
| **[RF-02]** | US-02 | Clase InsumoMultimedia | `formato` IN [".mp3", ".wav"] |
| **[RF-03]** | US-02 | Clase RequisitoExtraido | `estado_revision` = "Sugerido_IA" |
| **[RF-04]** | US-01 / US-02 | Clase RequisitoExtraido | `estado_revision` == "Aprobado" |
