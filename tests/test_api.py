from fastapi.testclient import TestClient
from app.main import app
import time

client = TestClient(app)

def test_basic_ingestion():
    payload = {
        "user_id": "user_123",
        "document_id": "doc_abc",
        "content": "Section 1\nThis is the content.\n\nSection 2\nMore content here."
    }
    
    response = client.post("/ingest", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert len(data["chunks"]) == 2
    assert data["status"] == "completed"
