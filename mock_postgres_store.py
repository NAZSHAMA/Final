"""
Mock PostgreSQL Metadata Store for Testing the AI-Humanoid Robotics Book RAG System
This implementation uses in-memory storage to avoid external dependencies during testing
"""
import asyncio
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime

from ..rag_backend.models import DocumentChunk

logger = logging.getLogger(__name__)


class MockDocumentMetadata:
    """
    Mock class to represent document metadata for testing
    """
    def __init__(self, id: str, title: str, content_preview: str, source_url: str, 
                 section: str, metadata_json: Optional[Dict[str, Any]] = None):
        self.id = id
        self.title = title
        self.content_preview = content_preview
        self.source_url = source_url
        self.section = section
        self.metadata_json = metadata_json or {}
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()


class MockPostgreSQLMetadataStore:
    """
    Mock PostgreSQL-based metadata store for testing purposes.
    This avoids the need for an actual PostgreSQL database during testing.
    """
    
    def __init__(self):
        self.documents: Dict[str, MockDocumentMetadata] = {}
        logger.info("MockPostgreSQLMetadataStore initialized for testing")
    
    def get_session(self):
        """
        Mock session - no-op for in-memory implementation
        """
        pass
    
    async def add_metadata(self, doc_id: str, title: str, content_preview: str, 
                          source_url: str, section: str, metadata: Optional[Dict[str, Any]] = None) -> bool:
        """
        Add metadata for a document to the mock store
        """
        try:
            # Create a new MockDocumentMetadata record
            doc_metadata = MockDocumentMetadata(
                id=doc_id,
                title=title,
                content_preview=content_preview,
                source_url=source_url,
                section=section,
                metadata_json=metadata or {}
            )
            
            self.documents[doc_id] = doc_metadata
            
            logger.info(f"Metadata added for document {doc_id}")
            return True
        except Exception as e:
            logger.error(f"Error adding metadata for document {doc_id}: {e}")
            return False
    
    async def get_metadata(self, doc_id: str) -> Optional[MockDocumentMetadata]:
        """
        Retrieve metadata for a document from the mock store
        """
        try:
            doc_metadata = self.documents.get(doc_id)
            
            if doc_metadata:
                logger.info(f"Metadata retrieved for document {doc_id}")
            else:
                logger.warning(f"No metadata found for document {doc_id}")
            
            return doc_metadata
        except Exception as e:
            logger.error(f"Error retrieving metadata for document {doc_id}: {e}")
            return None
    
    async def update_metadata(self, doc_id: str, **updates) -> bool:
        """
        Update metadata for a document in the mock store
        """
        try:
            doc_metadata = self.documents.get(doc_id)
            
            if not doc_metadata:
                logger.warning(f"Cannot update metadata: document {doc_id} not found")
                return False
            
            # Update the fields
            for field, value in updates.items():
                if hasattr(doc_metadata, field):
                    setattr(doc_metadata, field, value)
            
            doc_metadata.updated_at = datetime.utcnow()
            
            logger.info(f"Metadata updated for document {doc_id}")
            return True
        except Exception as e:
            logger.error(f"Error updating metadata for document {doc_id}: {e}")
            return False
    
    async def delete_metadata(self, doc_id: str) -> bool:
        """
        Delete metadata for a document from the mock store
        """
        try:
            if doc_id in self.documents:
                del self.documents[doc_id]
                logger.info(f"Metadata deleted for document {doc_id}")
                return True
            else:
                logger.warning(f"No metadata found to delete for document {doc_id}")
                return False
        except Exception as e:
            logger.error(f"Error deleting metadata for document {doc_id}: {e}")
            return False
    
    async def search_metadata(self, section: Optional[str] = None, 
                             title_contains: Optional[str] = None, 
                             limit: int = 10) -> List[MockDocumentMetadata]:
        """
        Search for document metadata based on various criteria
        """
        try:
            results = list(self.documents.values())
            
            # Apply filters if provided
            if section:
                results = [doc for doc in results if doc.section == section]
            
            if title_contains:
                results = [doc for doc in results if title_contains.lower() in doc.title.lower()]
            
            # Apply limit
            results = results[:limit]
            
            logger.info(f"Metadata search completed, found {len(results)} results")
            return results
        except Exception as e:
            logger.error(f"Error searching metadata: {e}")
            return []