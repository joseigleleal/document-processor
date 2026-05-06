import datetime
from .schemas import ExtractedData, ProcessedResponse

class GeminiService:
    @staticmethod
    def mock_process(document_id: str) -> ProcessedResponse:
        # Aquí simulamos la "IA" devolviendo datos fijos como pide la prueba
        extracted = ExtractedData(
            document_type="invoice",
            customer_name="Example Customer",
            total_amount=125000.0,
            currency="CLP",
            issue_date="2026-04-20"
        )
        
        return ProcessedResponse(
            document_id=document_id,
            status="processed",
            extracted_data=extracted,
            processed_at=datetime.datetime.now()
        )

class SecurityService:
    @staticmethod
    def validate_content(object_name: str):
        forbidden_keywords = ["virus", "malware", "hack"]
        for word in forbidden_keywords:
            if word in object_name.lower():
                # Devolvemos el motivo del bloqueo
                return False, f"Palabra prohibida detectada: {word}"
        return True, None
