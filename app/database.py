# Simulación de una base de datos en memoria (un set es ideal para buscar IDs rápido)
processed_documents = set()

def is_already_processed(document_id: str) -> bool:
    """Verifica si el documento ya fue procesado antes."""
    return document_id in processed_documents

def save_as_processed(document_id: str):
    """Guarda el ID del documento para evitar duplicados."""
    processed_documents.add(document_id)
