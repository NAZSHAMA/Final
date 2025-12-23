"""
Qdrant Vector Store Implementation for the AI-Humanoid Robotics Book RAG System
"""
import asyncio
import logging
from typing import List, Dict, Any, Optional
from uuid import uuid4
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import Distance, VectorParams, PointStruct
import openai
from pydantic import BaseModel

from ..rag_backend.models import DocumentChunk
from ..rag_backend.config import settings

logger = logging.getLogger(__name__)


class QdrantVectorStore:
    """
    Vector store implementation using Qdrant for the AI-Humanoid Robotics Book RAG System.
    """
    
    def __init__(self):
        # Initialize Qdrant client
        if settings.qdrant_api_key:
            self.client = QdrantClient(
                url=settings.qdrant_url,
                api_key=settings.qdrant_api_key,
                prefer_grpc=True
            )
        else:
            self.client = QdrantClient(url=settings.qdrant_url)
        
        # Set up OpenAI client for embeddings
        openai.api_key = settings.openai_api_key
        
        # Initialize the collection if it doesn't exist
        self._initialize_collection()
        
        logger.info(f"QdrantVectorStore initialized with collection: {settings.qdrant_collection_name}")
    
    def _initialize_collection(self):
        """
        Initialize the Qdrant collection if it doesn't exist.
        """
        try:
            # Check if collection exists
            collections = self.client.get_collections()
            collection_names = [c.name for c in collections.collections]
            
            if settings.qdrant_collection_name not in collection_names:
                # Create a new collection
                self.client.create_collection(
                    collection_name=settings.qdrant_collection_name,
                    vectors_config=VectorParams(
                        size=settings.embedding_dimensions,
                        distance=Distance.COSINE
                    )
                )
                logger.info(f"Created new Qdrant collection: {settings.qdrant_collection_name}")
            else:
                logger.info(f"Using existing Qdrant collection: {settings.qdrant_collection_name}")
        except Exception as e:
            logger.error(f"Error initializing Qdrant collection: {e}")
            raise
    
    async def add_document(self, document_chunk: DocumentChunk) -> str:
        """
        Add a document chunk to the Qdrant vector store with its embedding.
        """
        try:
            # Generate embedding for the content using OpenAI
            embedding = await self._generate_embedding(document_chunk.content)
            
            # Generate a unique ID for the document
            doc_id = str(uuid4()) if document_chunk.id is None else document_chunk.id
            
            # Prepare the payload with document metadata
            payload = {
                "title": document_chunk.title,
                "content": document_chunk.content,
                "metadata": document_chunk.metadata or {}
            }
            
            # Prepare the point to insert into Qdrant
            points = [
                PointStruct(
                    id=doc_id,
                    vector=embedding,
                    payload=payload
                )
            ]
            
            # Insert the point into Qdrant
            self.client.upsert(
                collection_name=settings.qdrant_collection_name,
                points=points
            )
            
            logger.info(f"Document added to Qdrant with ID: {doc_id}")
            return doc_id
        except Exception as e:
            logger.error(f"Error adding document to Qdrant: {e}")
            raise
    
    async def _generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for the given text using OpenAI's embedding model.
        """
        try:
            # For very long texts, we might need to chunk them
            # But for now, we'll use the text as is
            response = openai.embeddings.create(
                input=text,
                model=settings.embedding_model
            )
            
            # Extract the embedding from the response
            embedding = response.data[0].embedding
            return embedding
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            raise
    
    async def search(self, query: str, limit: int = 5, filters: Optional[Dict] = None) -> List[DocumentChunk]:
        """
        Perform a semantic search in the Qdrant vector store.
        """
        try:
            logger.info(f"Performing semantic search for query: '{query[:50]}...', limit: {limit}")
            
            # Generate embedding for the query
            query_embedding = await self._generate_embedding(query)
            
            # Prepare filters if provided
            qdrant_filters = None
            if filters:
                qdrant_filters = models.Filter(
                    must=[
                        models.FieldCondition(
                            key=f"metadata.{key}",
                            match=models.MatchValue(value=value)
                        )
                        for key, value in filters.items()
                    ]
                )
            
            # Perform the search in Qdrant
            search_results = self.client.search(
                collection_name=settings.qdrant_collection_name,
                query_vector=query_embedding,
                limit=limit,
                query_filter=qdrant_filters,
                with_payload=True
            )
            
            # Convert search results to DocumentChunk objects
            results = []
            for hit in search_results:
                payload = hit.payload
                metadata = payload.get("metadata", {})
                
                doc_chunk = DocumentChunk(
                    id=hit.id,
                    title=payload.get("title", ""),
                    content=payload.get("content", ""),
                    metadata=metadata,
                    relevance_score=hit.score  # Qdrant returns relevance scores
                )
                results.append(doc_chunk)
            
            logger.info(f"Semantic search completed, found {len(results)} results")
            return results
        except Exception as e:
            logger.error(f"Error performing search in Qdrant: {e}")
            raise
    
    async def delete_document(self, doc_id: str) -> bool:
        """
        Delete a document from the Qdrant vector store.
        """
        try:
            # Delete the point from Qdrant
            self.client.delete(
                collection_name=settings.qdrant_collection_name,
                points_selector=models.PointIdsList(
                    points=[doc_id]
                )
            )
            
            logger.info(f"Document {doc_id} deleted from Qdrant")
            return True
        except Exception as e:
            logger.error(f"Error deleting document from Qdrant: {e}")
            return False
    
    async def update_document(self, doc_id: str, document_chunk: DocumentChunk) -> bool:
        """
        Update an existing document in the Qdrant vector store.
        """
        try:
            # First, delete the existing document
            if not await self.delete_document(doc_id):
                return False
            
            # Add the updated document
            new_id = await self.add_document(document_chunk)
            
            # If the ID changed, we need to return False to indicate the update failed
            if new_id != doc_id:
                logger.warning(f"Document ID changed during update from {doc_id} to {new_id}")
                return False
            
            logger.info(f"Document {doc_id} updated in Qdrant")
            return True
        except Exception as e:
            logger.error(f"Error updating document in Qdrant: {e}")
            return False