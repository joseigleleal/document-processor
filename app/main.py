from fastapi import FastAPI, HTTPException
from .schemas import DocumentEvent, ProcessedResponse
from .services import GeminiService, SecurityService
from .database import is_already_processed, save_as_processed # Importa la "DB"

app = FastAPI(title="Document Processor Mock")

@app.post("/process", response_model=ProcessedResponse)
async def process_document(event: DocumentEvent):
    # 1. Idempotencia: Verificar si ya existe
    if is_already_processed(event.document_id):
        raise HTTPException(status_code=409, detail=f"Documento {event.document_id} ya fue procesado")

    # 2. Seguridad (Model Armor)
    is_safe, reason = SecurityService.validate_content(event.object_name)
    if not is_safe:
        print(f"⚠️ BLOQUEO DE SEGURIDAD: Documento {event.document_id} rechazado por: {reason}")
        raise HTTPException(status_code=400, detail=reason)

    # 3. Procesamiento
    result = GeminiService.mock_process(event.document_id)
    
    # 4. Guardar en "DB"
    save_as_processed(event.document_id)
    
    return result
