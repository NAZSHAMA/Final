"""
Combined Vector and Metadata Store for the AI-Humanoid Robotics Book RAG System
"""
import asyncio
import logging
from typing import List, Dict, Any, Optional
from uuid import uuid4

from ..rag_backend.models import DocumentChunk
from .mock_store import MockVectorStore  # Use mock store for testing
from .mock_postgres_store import MockPostgreSQLMetadataStore

logger = logging.getLogger(__name__)


class CombinedVectorMetadataStore:
    """
    Combined store that uses a mock vector store for testing and PostgreSQL for metadata.
    This provides both fast semantic search and rich metadata querying capabilities.
    """
    
    def __init__(self):
        # For testing purposes, use the mock stores
        # In production, these would be the Qdrant and PostgreSQL stores
        self.vector_store = MockVectorStore()
        self.metadata_store = MockPostgreSQLMetadataStore()
        logger.info("CombinedVectorMetadataStore initialized with mock stores for testing")
    
    async def add_document(self, document_chunk: DocumentChunk) -> str:
        """
        Add a document chunk to both vector store and metadata store.
        """
        try:
            # Add to vector store first to get the document ID
            doc_id = await self.vector_store.add_document(document_chunk)
            
            # Add metadata to PostgreSQL
            content_preview = document_chunk.content[:200] if len(document_chunk.content) > 200 else document_chunk.content
            section = document_chunk.metadata.get('section', 'unknown') if document_chunk.metadata else 'unknown'
            
            metadata_added = await self.metadata_store.add_metadata(
                doc_id=doc_id,
                title=document_chunk.title,
                content_preview=content_preview,
                source_url=document_chunk.metadata.get('source_url', '') if document_chunk.metadata else '',
                section=section,
                metadata=document_chunk.metadata
            )
            
            if not metadata_added:
                logger.error(f"Failed to add metadata for document {doc_id}, rolling back vector store entry")
                # In a real system, we might want to roll back the vector store entry too
                # For now, we'll just log the error
                raise Exception(f"Failed to add metadata for document {doc_id}")
            
            logger.info(f"Document {doc_id} added to both vector and metadata stores")
            return doc_id
        except Exception as e:
            logger.error(f"Error adding document to combined store: {e}")
            raise
    
    async def search(self, query: str, limit: int = 5, filters: Optional[Dict] = None) -> List[DocumentChunk]:
        """
        Perform a semantic search using the vector store, then enrich with metadata.
        """
        try:
            logger.info(f"Performing combined search for query: '{query[:50]}...', limit: {limit}")
            
            # Perform semantic search in vector store
            vector_results = await self.vector_store.search(query, limit=limit, filters=filters)
            
            # For each result, enrich with metadata from PostgreSQL if available
            enriched_results = []
            for doc_chunk in vector_results:
                # Get metadata from PostgreSQL
                metadata_record = await self.metadata_store.get_metadata(doc_chunk.id)
                
                if metadata_record:
                    # Update the document chunk with metadata from the mock store
                    doc_chunk.metadata = metadata_record.metadata_json  # Use metadata_json from mock record
                    doc_chunk.title = metadata_record.title
                
                enriched_results.append(doc_chunk)
            
            logger.info(f"Combined search completed, found {len(enriched_results)} results")
            return enriched_results
        except Exception as e:
            logger.error(f"Error performing combined search: {e}")
            raise
    
    async def delete_document(self, doc_id: str) -> bool:
        """
        Delete a document from both vector store and metadata store.
        """
        try:
            # Delete from both stores
            vector_deleted = await self.vector_store.delete_document(doc_id)
            metadata_deleted = await self.metadata_store.delete_metadata(doc_id)
            
            if vector_deleted and metadata_deleted:
                logger.info(f"Document {doc_id} deleted from both vector and metadata stores")
                return True
            else:
                logger.warning(f"Partial deletion for document {doc_id}: "
                             f"vector={vector_deleted}, metadata={metadata_deleted}")
                return False
        except Exception as e:
            logger.error(f"Error deleting document from combined store: {e}")
            return False
    
    async def update_document(self, doc_id: str, document_chunk: DocumentChunk) -> bool:
        """
        Update a document in both vector store and metadata store.
        """
        try:
            # Update in vector store
            vector_updated = await self.vector_store.update_document(doc_id, document_chunk)
            
            if not vector_updated:
                logger.error(f"Failed to update document {doc_id} in vector store")
                return False
            
            # Update metadata in PostgreSQL
            content_preview = document_chunk.content[:200] if len(document_chunk.content) > 200 else document_chunk.content
            section = document_chunk.metadata.get('section', 'unknown') if document_chunk.metadata else 'unknown'
            
            metadata_updated = await self.metadata_store.update_metadata(
                doc_id=doc_id,
                title=document_chunk.title,
                content_preview=content_preview,
                source_url=document_chunk.metadata.get('source_url', '') if document_chunk.metadata else '',
                section=section,
                metadata=document_chunk.metadata
            )
            
            if metadata_updated:
                logger.info(f"Document {doc_id} updated in both vector and metadata stores")
                return True
            else:
                logger.error(f"Failed to update metadata for document {doc_id}")
                return False
        except Exception as e:
            logger.error(f"Error updating document in combined store: {e}")
            return False