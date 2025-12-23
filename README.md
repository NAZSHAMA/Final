# AI-Humanoid Robotics Book

An AI-Native, Spec-Driven Book with Embedded RAG Intelligence

## Project Overview

This project implements a comprehensive, AI-native book on Humanoid Robotics using Claude Code and Spec-Kit Plus. The book is authored, structured, and validated through explicit specifications, published via Docusaurus to GitHub Pages, and enhanced with an embedded Retrieval-Augmented Generation (RAG) chatbot capable of answering questions strictly from the book's content.

## Features

- **Comprehensive Content**: Covers all aspects of humanoid robotics from fundamentals to advanced systems
- **Interactive RAG Chatbot**: Ask questions about the book content and get accurate answers
- **Specification-Driven**: All content and functionality follow explicit specifications
- **AI-Native Design**: Built with AI capabilities from the ground up
- **Embodied Intelligence Focus**: Emphasizes how intelligence emerges through physical interaction

## Architecture

The project consists of:

1. **Frontend**: Docusaurus-based documentation site with interactive components
2. **Backend**: FastAPI-based RAG system with vector storage
3. **Storage**: Qdrant for vector embeddings and PostgreSQL for metadata
4. **AI Integration**: OpenAI models for content generation and response synthesis

## Getting Started

### Prerequisites

- Node.js (version 18 or higher)
- Python (version 3.9 or higher)
- Git

### Local Development

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd ai-humanoid-robotics-book
   ```

2. **Set up the frontend:**
   ```bash
   npm install
   npm start
   ```

3. **Set up the backend:**
   ```bash
   cd backend
   pip install -r requirements.txt
   # Set up environment variables in .env
   uvicorn rag_backend.main:app --reload
   ```

4. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - Backend docs: http://localhost:8000/docs

### Environment Configuration

Create a `.env` file in the `backend/` directory:

```env
# Qdrant Configuration
QDRANT_URL=your-qdrant-url
QDRANT_API_KEY=your-qdrant-api-key
QDRANT_COLLECTION_NAME=ai_humanoid_robotics_book

# PostgreSQL Configuration (Neon)
POSTGRES_CONNECTION_STRING=your-postgres-connection-string

# OpenAI Configuration
OPENAI_API_KEY=your-openai-api-key

# Application settings
LOG_LEVEL=INFO
```

## Project Structure

```
ai-humanoid-robotics-book/
├── docs/                 # Book content in Docusaurus format
├── backend/              # RAG chatbot backend services
│   ├── rag_backend/      # Main RAG system implementation
│   ├── vector_store/     # Vector and metadata storage
│   └── requirements.txt  # Python dependencies
├── specs/                # Specifications for each book section
├── history/              # Prompt history records and ADRs
├── src/                  # Docusaurus source files
├── static/               # Static assets
├── docusaurus.config.ts  # Docusaurus configuration
├── package.json          # Frontend dependencies
└── DEPLOYMENT.md         # Deployment instructions
```

## Content Organization

The book is organized into several parts:

1. **Introduction and Fundamentals**: Establishing the foundation for understanding humanoid robotics
2. **Core Concepts**: Exploring perception, planning, and control systems
3. **Advanced Systems**: Covering Vision-Language-Action (VLA) systems and sim-to-real transfer
4. **Ethics and Safety**: Addressing the societal implications of humanoid robots

## RAG System

The Retrieval-Augmented Generation (RAG) system allows users to ask questions about the book content and receive accurate answers grounded in the text. The system:

- Stores book content as vector embeddings in Qdrant
- Uses PostgreSQL for metadata storage
- Generates responses using OpenAI models
- Ensures all responses are grounded in the book content
- Provides source citations for transparency

## Development Guidelines

This project follows a specification-driven development approach:

1. All features begin with a clear specification
2. Implementation follows the specification precisely
3. Testing validates against the specification
4. Documentation is created alongside the implementation

## Contributing

1. Review the project specifications in the `specs/` directory
2. Follow the established code patterns and architecture
3. Ensure all changes are covered by appropriate tests
4. Update documentation as needed
5. Submit pull requests for review

## Deployment

For deployment instructions, see [DEPLOYMENT.md](./DEPLOYMENT.md).

## License

This project is licensed under the terms specified in the LICENSE file.

## Acknowledgments

- Docusaurus for the documentation framework
- FastAPI for the backend framework
- Qdrant for vector storage
- OpenAI for language models
- The open-source community for various tools and libraries used in this project