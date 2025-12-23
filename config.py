"""
Configuration module for the AI-Humanoid Robotics Book RAG System
"""
import os
from pydantic import BaseModel
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings(BaseModel):
    # Qdrant Configuration
    qdrant_url: str = os.getenv("QDRANT_URL", "http://localhost:6333")
    qdrant_api_key: str = os.getenv("QDRANT_API_KEY", "")
    qdrant_collection_name: str = os.getenv("QDRANT_COLLECTION_NAME", "ai_humanoid_robotics_book")
    
    # PostgreSQL Configuration
    postgres_connection_string: str = os.getenv("POSTGRES_CONNECTION_STRING", 
                                               "postgresql://username:password@localhost/dbname")
    
    # OpenAI Configuration
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    
    # Application settings
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    
    # Embedding settings
    embedding_model: str = "text-embedding-ada-002"
    embedding_dimensions: int = 1536  # Standard for OpenAI's text-embedding-ada-002
    
    # Search settings
    default_search_limit: int = 5
    min_relevance_score: float = 0.3

# Create a global settings instance
settings = Settings()