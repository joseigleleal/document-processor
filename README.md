# Document Processor AI Service 🚀

Servicio backend desarrollado con **FastAPI** para el procesamiento automatizado de eventos de documentos, simulando una arquitectura reactiva en **Google Cloud Platform**.

Este servicio recibe eventos de creación de documentos (simulando triggers de Cloud Storage/Eventarc), realiza validaciones de seguridad, procesa la información mediante un modelo de IA (Gemini) y garantiza la idempotencia de los datos.

## 🛠️ Tecnologías utilizadas

*   **Python 3.11**
*   **FastAPI**: Framework web de alto rendimiento.
*   **Pydantic**: Validación de esquemas y datos.
*   **Docker**: Contenerización para despliegue en la nube (Cloud Run/GKE).
*   **Uvicorn**: Servidor ASGI para producción.

## 📋 Características principales

1.  **Validación de Esquemas**: Uso de modelos Pydantic para asegurar que los eventos recibidos cumplan con el formato bancario.
2.  **Idempotencia**: Implementación de un mecanismo de control para evitar el doble procesamiento de un mismo `document_id`.
3.  **Simulación de Model Armor**: Filtro de seguridad que bloquea nombres de archivos sospechosos.
4.  **Respuesta Estructurada**: Entrega de datos simulando la extracción real de Gemini 1.5/2.0 Flash.

## 🚀 Instrucciones de ejecución

### Opción A: Ejecución Local (Python)

1.  **Crear entorno virtual (opcional):**

    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\(\Scripts\activate\)
    ```
2.  **Instalar dependencias:**

    ```bash
    pip install -r requirements.txt
    ```
3.  **Iniciar el servidor:**

    ```bash
    uvicorn app.main:app --reload
    ```

    El servicio estará disponible en: `http://127.0.0.1:8000`

### Opción B: Ejecución con Docker (Recomendado para Cloud)

1.  **Construir la imagen:**

    ```bash
    docker build -t document-processor .
    ```
2.  **Correr el contenedor:**

    ```bash
    docker run -p 8000:8000 document-processor
    ```

---

## 🧪 Pruebas y Validación

### 1. Prueba de procesamiento exitoso

Ejecuta el siguiente comando en tu terminal para simular un evento:

```bash
curl -X POST http://127.0.0.1:8000/process \
     -H "Content-Type: application/json" \
     -d '{
 "event_id": "evt-123",
 "document_id": "doc-456",
 "bucket": "customer-documents",
 "object_name": "uploads/doc-456.pdf",
 "content_type": "application/pdf",
 "created_at": "2026-04-29T10:00:00Z"
}'
```

### 2. Prueba de Idempotencia (Repetir el comando anterior)

Si ejecutas el mismo comando una segunda vez, el servicio responderá con un error **409 Conflict**, indicando que el documento ya fue procesado.


---

### 3. Prueba de Seguridad (Model Armor)
Simula el bloqueo de un archivo sospechoso basándose en el nombre:

```bash
curl -X POST http://127.0.0.1:8000/process \
     -H "Content-Type: application/json" \
     -d '{
 "event_id": "test-evt-003",
 "document_id": "test-doc-003",
 "bucket": "test-bucket",
 "object_name": "malware_virus_detect.pdf",
 "content_type": "application/pdf",
 "created_at": "2026-05-05T10:00:00Z"
}'
```
> **Respuesta esperada:** `400 Bad Request` indicando el bloqueo por seguridad.

---

## 🛡️ Manejo de Errores y Observabilidad

El servicio implementa validaciones proactivas para asegurar la integridad de la operación:


| Código HTTP | Escenario | Resultado |
| :--- | :--- | :--- |
| **200 OK** | Éxito | Procesa el documento y devuelve la extracción. |
| **400 Bad Request** | Seguridad | Bloquea archivos con nombres sospechosos (Simulación Model Armor). |
| **409 Conflict** | Idempotencia | Detecta si el `document_id` ya fue procesado previamente. |
| **422 Unprocessable** | Esquema | Error en el formato JSON enviado (Validación Pydantic). |

Cada error genera un log detallado en la consola, facilitando la integración con **Cloud Logging** en entornos productivos.

---


## ☁️ Diseño de Arquitectura (GCP)

Para detalles sobre cómo escalar esta solución a un entorno productivo usando **Eventarc, Pub/Sub, Cloud Run y Vertex AI**, consulta el archivo [ARCHITECTURE.md](./ARCHITECTURE.md).
