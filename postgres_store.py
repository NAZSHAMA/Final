"""
PostgreSQL Module for Metadata Storage in the AI-Humanoid Robotics Book RAG System
"""
import asyncio
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime
from sqlalchemy import create_engine, Column, String, DateTime, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql import func
import asyncpg

from ..rag_backend.config import settings

logger = logging.getLogger(__name__)

# SQLAlchemy setup
Base = declarative_base()

class DocumentMetadata(Base):
    """
    SQLAlchemy model for storing document metadata in PostgreSQL
    """
    __tablename__ = "document_metadata"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, index=True)
    content_preview = Column(Text)  # First 200 chars of content
    source_url = Column(String)
    section = Column(String, index=True)  # Which book section this belongs to
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    metadata_json = Column(JSON)  # Additional metadata as JSON (renamed from 'metadata')


class PostgreSQLMetadataStore:
    """
    PostgreSQL-based metadata store for the AI-Humanoid Robotics Book RAG System.
    """
    
    def __init__(self):
        # Create the database engine
        self.engine = create_engine(settings.postgres_connection_string)
        
        # Create tables if they don't exist
        Base.metadata.create_all(self.engine)
        
        # Create session factory
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        
        logger.info("PostgreSQLMetadataStore initialized")
    
    def get_session(self):
        """
        Get a new database session
        """
        return self.SessionLocal()
    
    async def add_metadata(self, doc_id: str, title: str, content_preview: str, 
                          source_url: str, section: str, metadata: Optional[Dict[str, Any]] = None) -> bool:
        """
        Add metadata for a document to PostgreSQL
        """
        try:
            session = self.get_session()
            
            # Create a new DocumentMetadata record
            doc_metadata = DocumentMetadata(
                id=doc_id,
                title=title,
                content_preview=content_preview,
                source_url=source_url,
                section=section,
                metadata_json=metadata or {}
            )
            
            session.add(doc_metadata)
            session.commit()
            
            logger.info(f"Metadata added for document {doc_id}")
            return True
        except Exception as e:
            logger.error(f"Error adding metadata for document {doc_id}: {e}")
            session.rollback()
            return False
        finally:
            session.close()
    
    async def get_metadata(self, doc_id: str) -> Optional[DocumentMetadata]:
        """
        Retrieve metadata for a document from PostgreSQL
        """
        try:
            session = self.get_session()
            
            # Query for the document metadata
            doc_metadata = session.query(DocumentMetadata).filter(DocumentMetadata.id == doc_id).first()
            
            if doc_metadata:
                logger.info(f"Metadata retrieved for document {doc_id}")
            else:
                logger.warning(f"No metadata found for document {doc_id}")
            
            return doc_metadata
        except Exception as e:
            logger.error(f"Error retrieving metadata for document {doc_id}: {e}")
            return None
        finally:
            session.close()
    
    async def update_metadata(self, doc_id: str, **updates) -> bool:
        """
        Update metadata for a document in PostgreSQL
        """
        try:
            session = self.get_session()
            
            # Find the document and update its fields
            doc_metadata = session.query(DocumentMetadata).filter(DocumentMetadata.id == doc_id).first()
            
            if not doc_metadata:
                logger.warning(f"Cannot update metadata: document {doc_id} not found")
                return False
            
            # Update the fields
            for field, value in updates.items():
                if field == 'metadata':  # Map 'metadata' to 'metadata_json' for compatibility
                    setattr(doc_metadata, 'metadata_json', value)
                elif hasattr(doc_metadata, field):
                    setattr(doc_metadata, field, value)
            
            doc_metadata.updated_at = datetime.utcnow()
            session.commit()
            
            logger.info(f"Metadata updated for document {doc_id}")
            return True
        except Exception as e:
            logger.error(f"Error updating metadata for document {doc_id}: {e}")
            session.rollback()
            return False
        finally:
            session.close()
    
    async def delete_metadata(self, doc_id: str) -> bool:
        """
        Delete metadata for a document from PostgreSQL
        """
        try:
            session = self.get_session()
            
            # Find and delete the document metadata
            result = session.query(DocumentMetadata).filter(DocumentMetadata.id == doc_id).delete()
            session.commit()
            
            if result > 0:
                logger.info(f"Metadata deleted for document {doc_id}")
                return True
            else:
                logger.warning(f"No metadata found to delete for document {doc_id}")
                return False
        except Exception as e:
            logger.error(f"Error deleting metadata for document {doc_id}: {e}")
            session.rollback()
            return False
        finally:
            session.close()
    
    async def search_metadata(self, section: Optional[str] = None, 
                             title_contains: Optional[str] = None, 
                             limit: int = 10) -> List[DocumentMetadata]:
        """
        Search for document metadata based on various criteria
        """
        try:
            session = self.get_session()
            
            # Start building the query
            query = session.query(DocumentMetadata)
            
            # Apply filters if provided
            if section:
                query = query.filter(DocumentMetadata.section == section)
            
            if title_contains:
                query = query.filter(DocumentMetadata.title.contains(title_contains))
            
            # Apply limit and execute
            results = query.limit(limit).all()
            
            logger.info(f"Metadata search completed, found {len(results)} results")
            return results
        except Exception as e:
            logger.error(f"Error searching metadata: {e}")
            return []
        finally:
            session.close()