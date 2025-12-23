"""
Mock Vector Store Implementation for Testing the AI-Humanoid Robotics Book RAG System
This implementation uses in-memory storage to avoid external dependencies during testing
"""
import asyncio
import logging
from typing import List, Dict, Any, Optional
from uuid import uuid4
import numpy as np
from numpy.linalg import norm
from pydantic import BaseModel

from ..rag_backend.models import DocumentChunk
from ..rag_backend.config import settings

logger = logging.getLogger(__name__)


class MockVectorStore:
    """
    A simple in-memory vector store for testing purposes.
    This avoids the need for external dependencies like Qdrant during testing.
    """
    
    def __init__(self):
        self.documents: Dict[str, DocumentChunk] = {}
        self.embeddings: Dict[str, np.ndarray] = {}  # Store embeddings as numpy arrays
        logger.info("MockVectorStore initialized for testing")
    
    async def add_document(self, document_chunk: DocumentChunk) -> str:
        """
        Add a document chunk to the vector store with its embedding.
        """
        # Generate a unique ID for the document
        doc_id = str(uuid4())
        
        # Generate a simulated embedding (in a real system, this would come from an embedding model)
        embedding = self._generate_embedding(document_chunk.content)
        
        # Store the document and its embedding
        document_chunk.id = doc_id
        self.documents[doc_id] = document_chunk
        self.embeddings[doc_id] = embedding
        
        logger.info(f"Document added to mock vector store with ID: {doc_id}")
        return doc_id
    
    def _generate_embedding(self, text: str) -> np.ndarray:
        """
        Generate a simulated embedding for the given text.
        This is a simplified approach for testing - a real implementation would use a proper embedding model.
        """
        # Simple simulation: create a vector based on character frequencies
        text_lower = text.lower()
        embedding = np.zeros(settings.embedding_dimensions)  # Use the configured dimension size
        
        # Create a simple hash-based embedding
        for i, char in enumerate(text_lower[:settings.embedding_dimensions]):
            embedding[i] = ord(char) / 255.0  # Normalize character values
        
        # Normalize the embedding
        embedding = embedding / (norm(embedding) + 1e-10)
        
        return embedding
    
    async def search(self, query: str, limit: int = 5, filters: Optional[Dict] = None) -> List[DocumentChunk]:
        """
        Perform a semantic search in the vector store.
        """
        logger.info(f"Performing semantic search for query: '{query[:50]}...', limit: {limit}")
        
        if not self.documents:
            logger.warning("No documents in mock vector store")
            return []
        
        # Generate embedding for the query
        query_embedding = self._generate_embedding(query)
        
        # Calculate cosine similarity between query and all document embeddings
        similarities = []
        for doc_id, doc_embedding in self.embeddings.items():
            # Calculate cosine similarity
            similarity = np.dot(query_embedding, doc_embedding) / (
                norm(query_embedding) * norm(doc_embedding) + 1e-10
            )
            similarities.append((doc_id, similarity))
        
        # Sort by similarity (descending)
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        # Apply filters if provided
        if filters:
            filtered_similarities = []
            for doc_id, similarity in similarities:
                doc = self.documents[doc_id]
                include = True
                
                # Apply filters based on document metadata
                for key, value in filters.items():
                    if doc.metadata and key in doc.metadata:
                        if doc.metadata[key] != value:
                            include = False
                            break
                    else:
                        # If the filter key doesn't exist in metadata, exclude the document
                        include = False
                        break
                
                if include:
                    filtered_similarities.append((doc_id, similarity))
            
            similarities = filtered_similarities
        
        # Get the top 'limit' documents
        top_doc_ids = [doc_id for doc_id, _ in similarities[:limit]]
        
        # Create result list with relevance scores
        results = []
        for doc_id in top_doc_ids:
            doc = self.documents[doc_id]
            # Update the document with its relevance score
            doc_with_score = DocumentChunk(
                id=doc.id,
                title=doc.title,
                content=doc.content,
                metadata=doc.metadata,
                relevance_score=similarities[top_doc_ids.index(doc_id)][1]  # Get the similarity score
            )
            results.append(doc_with_score)
        
        logger.info(f"Semantic search completed, found {len(results)} results")
        return results
    
    async def delete_document(self, doc_id: str) -> bool:
        """
        Delete a document from the vector store.
        """
        if doc_id in self.documents:
            del self.documents[doc_id]
            del self.embeddings[doc_id]
            logger.info(f"Document {doc_id} deleted from mock vector store")
            return True
        else:
            logger.warning(f"Attempted to delete non-existent document {doc_id}")
            return False
    
    async def update_document(self, doc_id: str, document_chunk: DocumentChunk) -> bool:
        """
        Update an existing document in the vector store.
        """
        if doc_id in self.documents:
            # Generate new embedding
            embedding = self._generate_embedding(document_chunk.content)
            
            # Update the document and its embedding
            self.documents[doc_id] = document_chunk
            self.embeddings[doc_id] = embedding
            
            logger.info(f"Document {doc_id} updated in mock vector store")
            return True
        else:
            logger.warning(f"Attempted to update non-existent document {doc_id}")
            return False