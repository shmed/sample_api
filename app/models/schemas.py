from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class IngestionRequest(BaseModel):
    user_id: str
    document_id: str
    content: str

class DocumentChunk(BaseModel):
    chunk_id: str
    text: str
    metadata: Dict[str, Any] = {}
    embedding: Optional[List[float]] = None

class IngestionResponse(BaseModel):
    job_id: str
    status: str
    chunks: List[DocumentChunk]
