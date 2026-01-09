import uuid
from typing import List
from app.models.schemas import IngestionRequest, DocumentChunk, IngestionResponse
from app.services.processing import AIProcessor

class IngestionService:
    def __init__(self):
        self.ai_processor = AIProcessor()

    def process_document(self, request: IngestionRequest) -> IngestionResponse:
        """
        Orchestrates the ingestion workflow:
        1. Parsing/Chunking
        2. Metadata Extraction
        3. Embedding Generation
        """
        
        # 1. Parsing Strategy
        raw_chunks = request.content.split("\n\n")
        
        processed_chunks = []
        
        for text in raw_chunks:
            if not text.strip():
                continue
                
            chunk_id = str(uuid.uuid4())
            
            # 2. Enrichment (Metadata)
            metadata = self.ai_processor.extract_metadata(text)
            
            # 3. Enrichment (Embedding)
            embedding = self.ai_processor.generate_embedding(text)
            
            chunk = DocumentChunk(
                chunk_id=chunk_id,
                text=text.strip(),
                metadata=metadata,
                embedding=embedding
            )
            processed_chunks.append(chunk)

        return IngestionResponse(
            job_id=str(uuid.uuid4()),
            status="completed",
            chunks=processed_chunks
        )
