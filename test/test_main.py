from fastapi.testclient import TestClient
from app.main import app
import pytest

client = TestClient(app)

# 1. Test de Procesamiento Exitoso
def test_process_document_success():
    payload = {
        "event_id": "test-evt-001",
        "document_id": "test-doc-001",
        "bucket": "test-bucket",
        "object_name": "clean_file.pdf",
        "content_type": "application/pdf",
        "created_at": "2026-05-05T10:00:00Z"
    }
    response = client.post("/process", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "processed"
    assert response.json()["document_id"] == "test-doc-001"

# 2. Test de Idempotencia (Debe fallar al repetir ID)
def test_process_document_idempotency():
    payload = {
        "event_id": "test-evt-002",
        "document_id": "duplicate-id",
        "bucket": "test-bucket",
        "object_name": "file.pdf",
        "content_type": "application/pdf",
        "created_at": "2026-05-05T10:00:00Z"
    }
    # Primer envío: OK
    client.post("/process", json=payload)
    # Segundo envío: Error 409
    response = client.post("/process", json=payload)
    assert response.status_code == 409
    assert "ya fue procesado" in response.json()["detail"]

# 3. Test de Seguridad (Model Armor)
def test_process_document_security_block():
    payload = {
        "event_id": "test-evt-003",
        "document_id": "test-doc-003",
        "bucket": "test-bucket",
        "object_name": "malware_virus_detect.pdf",
        "content_type": "application/pdf",
        "created_at": "2026-05-05T10:00:00Z"
    }
    response = client.post("/process", json=payload)
    assert response.status_code == 400
    assert "Palabra prohibida" in response.json()["detail"]

