"""
Pydantic models for the AI-Humanoid Robotics Book RAG System
"""
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from uuid import UUID


class DocumentChunk(BaseModel):
    """
    Represents a chunk of a document that has been processed and stored in the vector database.
    """
    id: Optional[str] = Field(None, description="Unique identifier for the document chunk")
    title: str = Field(..., description="Title of the document chunk")
    content: str = Field(..., description="Content of the document chunk")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Metadata associated with the document chunk")
    relevance_score: float = Field(0.0, description="Relevance score of this chunk to a query")


class Source(BaseModel):
    """
    Represents a source document that contributed to an answer.
    """
    id: str = Field(..., description="Unique identifier for the source")
    title: str = Field(..., description="Title of the source document")
    content: str = Field(..., description="Relevant content from the source")
    url: Optional[str] = Field(None, description="URL to the source in the book")
    relevance_score: float = Field(..., description="Relevance score of this source to the query")


class QueryRequest(BaseModel):
    """
    Request model for querying the RAG system.
    """
    query: str = Field(..., min_length=1, max_length=1000, description="The user's query")
    filters: Optional[Dict[str, Any]] = Field(None, description="Filters to apply to the search")
    max_chunks: Optional[int] = Field(5, ge=1, le=20, description="Maximum number of document chunks to retrieve")


class QueryResponse(BaseModel):
    """
    Response model from the RAG system.
    """
    query: str = Field(..., description="The original user's query")
    response: str = Field(..., description="The generated response to the query")
    sources: List[Source] = Field(..., description="List of sources used to generate the response")
    confidence: float = Field(..., description="Confidence score of the response (0.0 to 1.0)")