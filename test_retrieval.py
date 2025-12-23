"""
Test script for the RAG system with sample content from the AI-Humanoid Robotics Book
"""
import asyncio
import sys
import os

# Add the parent directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from backend.rag_backend.rag_system import RAGSystem
from backend.rag_backend.models import DocumentChunk


async def test_retrieval():
    """
    Test the RAG system with sample content from the book
    """
    print("Initializing RAG System...")
    rag_system = RAGSystem()
    
    # Sample content from the book
    sample_docs = [
        {
            "title": "Introduction to AI-Humanoid Robotics",
            "content": "Humanoid robots are robots designed to resemble humans in form and movement. They typically have a head, torso, two arms, and two legs, though variations exist. The development of humanoid robots involves integrating multiple disciplines including mechanical engineering, electronics, computer science, and artificial intelligence. Early humanoid robots focused primarily on mechanical design and basic locomotion. However, recent advances in AI, particularly in machine learning, computer vision, and natural language processing, have enabled more sophisticated behaviors and interactions.",
            "metadata": {
                "section": "introduction",
                "chapter": "intro",
                "source_url": "/docs/introduction/intro"
            }
        },
        {
            "title": "Physical AI Foundations",
            "content": "Physical AI represents a paradigm shift in artificial intelligence, moving beyond purely digital systems to integrate intelligence with physical interaction. In the context of humanoid robotics, Physical AI encompasses the principles that enable robots to understand and interact with the physical world in ways that mirror human capabilities. Embodied cognition is the theory that many features of cognition, whether human or otherwise, are shaped by aspects of the entire body of the organism. In humanoid robotics, this means that the robot's physical form and interaction with the environment fundamentally influence its intelligence and behavior.",
            "metadata": {
                "section": "fundamentals",
                "chapter": "physical-ai-foundations",
                "source_url": "/docs/fundamentals/physical-ai-foundations"
            }
        },
        {
            "title": "Robotics Basics",
            "content": "Robotics is an interdisciplinary field that combines mechanical engineering, electrical engineering, computer science, and other disciplines to design, construct, operate, and use robots. For humanoid robotics, understanding fundamental robotics concepts is essential for creating systems that can move, sense, and interact with the world effectively. A robot is a programmable machine that can perform tasks automatically or with guidance. Key characteristics of robots include sensing, acting, processing, and autonomy. Humanoid robots are a special class of robots designed to resemble humans in form and function.",
            "metadata": {
                "section": "fundamentals",
                "chapter": "robotics-basics",
                "source_url": "/docs/fundamentals/robotics-basics"
            }
        }
    ]
    
    print("Adding sample documents to the RAG system...")
    doc_ids = []
    for doc_data in sample_docs:
        doc_chunk = DocumentChunk(
            title=doc_data["title"],
            content=doc_data["content"],
            metadata=doc_data["metadata"]
        )
        doc_id = await rag_system.add_document(doc_chunk)
        doc_ids.append(doc_id)
        print(f"Added document: {doc_data['title']} with ID: {doc_id}")
    
    print("\nTesting retrieval functionality...")
    
    # Test queries
    test_queries = [
        "What are humanoid robots?",
        "Explain embodied cognition in robotics",
        "What is the difference between static and dynamic balance?",
        "Tell me about robotics fundamentals",
        "How do humanoid robots perceive their environment?"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        response = await rag_system.process_query(query, max_chunks=3)
        print(f"Response: {response.response[:200]}...")
        print(f"Sources: {len(response.sources)} found")
        for i, source in enumerate(response.sources):
            print(f"  Source {i+1}: {source.title} (Relevance: {source.relevance_score:.2f})")
    
    print("\nTesting with filters...")
    # Test with filters
    filtered_response = await rag_system.process_query(
        "What are the fundamentals of robotics?",
        filters={"section": "fundamentals"},
        max_chunks=3
    )
    print(f"Filtered response: {filtered_response.response[:200]}...")
    print(f"Filtered sources: {len(filtered_response.sources)} found")
    
    # Clean up - delete test documents
    print("\nCleaning up test documents...")
    for doc_id in doc_ids:
        success = await rag_system.vector_store.delete_document(doc_id)
        if success:
            print(f"Deleted document with ID: {doc_id}")
        else:
            print(f"Failed to delete document with ID: {doc_id}")
    
    print("\nTest completed!")


if __name__ == "__main__":
    asyncio.run(test_retrieval())