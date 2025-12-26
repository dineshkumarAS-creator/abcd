from typing import Any, Dict


class _DummyDocumentExtractor:
    async def extract_document(self, file_path: str) -> Dict[str, Any]:
        return {
            "confidence": 0.0,
            "extraction_method": "stub",
            "needs_review": True,
            "processing_time_ms": 0,
        }


document_extractor = _DummyDocumentExtractor()
