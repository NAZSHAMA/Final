from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import os
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import the RAG components
from rag_backend.rag_system import RAGSystem
from rag_backend.models import QueryRequest, QueryResponse, DocumentChunk

# Initialize the FastAPI app
app = FastAPI(
    title="AI-Humanoid Robotics RAG API",
    description="Retrieval-Augmented Generation API for the AI-Humanoid Robotics book",
    version="1.0.0"
)

# Add CORS middleware to allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize the RAG system
rag_system = RAGSystem()

class HealthCheck(BaseModel):
    """Health check response"""
    status: str = Field(..., example="OK")
    message: str = Field(..., example="RAG system is operational")

@app.get("/", response_model=HealthCheck)
def read_root():
    """Root endpoint for health check"""
    return HealthCheck(status="OK", message="RAG system is operational")

@app.get("/health", response_model=HealthCheck)
def health_check():
    """Health check endpoint"""
    return HealthCheck(status="OK", message="RAG system is operational")

@app.post("/query", response_model=QueryResponse)
async def query_endpoint(request: QueryRequest):
    """
    Main endpoint for querying the RAG system.
    
    This endpoint accepts a user query and optional filters, retrieves relevant
    document chunks from the vector store, and generates a response using the LLM.
    """
    try:
        logger.info(f"Processing query: {request.query}")
        
        # Process the query through the RAG system
        response = await rag_system.process_query(
            query=request.query,
            filters=request.filters or {},
            max_chunks=request.max_chunks or 5
        )
        
        logger.info(f"Query processed successfully, retrieved {len(response.sources)} sources")
        return response
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

@app.post("/add_document")
async def add_document_endpoint(document: DocumentChunk):
    """
    Endpoint to add a document chunk to the vector store.
    
    This is used for indexing book content into the RAG system.
    """
    try:
        logger.info(f"Adding document to index: {document.title}")
        
        # Add the document to the vector store
        result = await rag_system.add_document(document)
        
        logger.info(f"Document added successfully: {result}")
        return {"message": "Document added successfully", "id": result}
    except Exception as e:
        logger.error(f"Error adding document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error adding document: {str(e)}")

@app.get("/search")
async def search_endpoint(
    query: str = Query(..., min_length=1, max_length=500),
    limit: int = Query(default=5, ge=1, le=20),
    filters: Optional[str] = None
):
    """
    Search endpoint for retrieving relevant document chunks based on a query.
    
    This endpoint performs semantic search in the vector store without generating
    a full response from the LLM.
    """
    try:
        logger.info(f"Performing search for query: {query}")
        
        # Parse filters if provided
        filter_dict = {}
        if filters:
            import json
            try:
                filter_dict = json.loads(filters)
            except json.JSONDecodeError:
                raise HTTPException(status_code=400, detail="Invalid filters JSON")
        
        # Perform the search
        results = await rag_system.search(query, limit=limit, filters=filter_dict)
        
        logger.info(f"Search completed, found {len(results)} results")
        return {"results": results}
    except Exception as e:
        logger.error(f"Error performing search: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error performing search: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)