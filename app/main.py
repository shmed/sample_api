from fastapi import FastAPI, HTTPException, Depends
from app.models.schemas import IngestionRequest, IngestionResponse
from app.services.ingestion import IngestionService
import uvicorn

app = FastAPI(title="Agentic Ingestion API")

# Dependency injection for the service
def get_ingestion_service():
    return IngestionService()

@app.post("/ingest", response_model=IngestionResponse)
async def ingest_document(
    request: IngestionRequest, 
    service: IngestionService = Depends(get_ingestion_service)
):
    """
    Submit a document for ingestion.
    Currently runs synchronously and returns the result immediately.
    """
    try:
        result = service.process_document(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """
    Simple health check endpoint.
    """
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
