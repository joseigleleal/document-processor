# Arquitectura de la Solución (GCP)

## Implementación Local
La solución actual usa **FastAPI** para simular el servicio backend, con una base de datos en memoria (Set) para manejar la idempotencia y mocks para Gemini y Model Armor.

## Implementación en Google Cloud Platform (Producción)
Para llevar esta solución a un entorno real y escalable en GCP, se utilizaría:

1.  **Cloud Storage:** Donde los clientes suben los archivos PDF.
2.  **Eventarc:** Para detectar el evento `google.cloud.storage.object.v1.finalized` y disparar el flujo.
3.  **Pub/Sub:** Como bus de eventos para desacoplar la carga y permitir reintentos automáticos.
4.  **Cloud Run:** Para hospedar este microservicio de Python en contenedores, permitiendo escalado automático a cero.
5.  **Vertex AI (Gemini):** Integración real mediante el SDK de Google Cloud para extracción de datos.
6.  **Cloud SQL (PostgreSQL):** Para persistir los resultados y validar la idempotencia de forma compartida entre instancias.
7.  **Secret Manager:** Para gestionar llaves de API o credenciales de base de datos.

## Estrategia de Idempotencia
En producción, se consultaría la base de datos PostgreSQL buscando el `document_id` antes de procesar. Se recomienda el uso de transacciones o una tabla de "proceso en curso" para evitar colisiones en ejecuciones paralelas.

## Diagrama de Arquitectura (Event-Driven)

A continuación se describe el flujo de datos optimizado para un entorno productivo en Google Cloud Platform:

```mermaid
flowchart LR
    A[Cloud Storage] -- 1. Upload PDF --> B[Eventarc / Pub-Sub]
    B -- 2. Trigger Event --> C[Cloud Run - Python Service]
    C -- 3. Security Filter --> D[Model Armor / Vertex AI]
    C -- 4. Extract Data --> D
    C -- 5. Check Idempotency --> E[(Cloud SQL - PostgreSQL)]
    C -- 6. Publish Result --> F[Pub/Sub - Output Topic]
    
    style C fill:#005596,color:#fff,stroke:#003d6b,stroke-width:2px
    style D fill:#6fc0db,color:#000,stroke:#58a9c4,stroke-width:2px
    style E fill:#f4f4f4,color:#333,stroke:#005596,stroke-width:2px
```


### Descripción del Flujo:
1.  **Ingesta**: Un usuario o sistema carga un documento en un Bucket de **Cloud Storage**.
2.  **Detección**: **Eventarc** captura el evento de creación y lo envía de forma asíncrona a través de un tópico de **Pub/Sub**.
3.  **Procesamiento**: El microservicio en **Cloud Run** recibe el mensaje. Realiza una validación de seguridad inicial y consulta la base de datos **Cloud SQL** para asegurar la idempotencia (evitar re-procesos).
4.  **IA**: Se invoca a **Vertex AI (Gemini)** para extraer la información estructurada del documento.
5.  **Persistencia y Salida**: El resultado se guarda en la base de datos y se publica en un tópico de salida de **Pub/Sub** para que otros servicios (notificaciones, contabilidad, etc.) puedan consumirlo.
