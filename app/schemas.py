from pydantic import BaseModel
from datetime import datetime
from typing import Dict

# Lo que recibimos (el evento de Cloud Storage/PubSub)
class DocumentEvent(BaseModel):
    event_id: str
    document_id: str
    bucket: str
    object_name: str
    content_type: str
    created_at: datetime

# Lo que Gemini extrae
class ExtractedData(BaseModel):
    document_type: str
    customer_name: str
    total_amount: float
    currency: str
    issue_date: str

# La respuesta final de nuestro servicio
class ProcessedResponse(BaseModel):
    document_id: str
    status: str
    extracted_data: ExtractedData
    model: str = "gemini-1.5-flash"
    prompt_version: str = "v1"
    processed_at: datetime
