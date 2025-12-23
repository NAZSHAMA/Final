# Deployment Guide for AI-Humanoid Robotics Book

This document provides instructions for deploying the AI-Humanoid Robotics Book project, including both the Docusaurus-based website and the RAG backend.

## Prerequisites

- Node.js (version 18 or higher)
- Python (version 3.9 or higher)
- Git
- A GitHub account for hosting the documentation site
- Access to cloud services for backend deployment (if needed)

## Deployment Architecture

The project consists of two main components:

1. **Frontend**: A Docusaurus-based website hosted on GitHub Pages
2. **Backend**: A FastAPI-based RAG system that can be deployed to various cloud platforms

## Deploying the Docusaurus Website to GitHub Pages

### 1. Local Development Setup

First, install the required dependencies:

```bash
cd ai-humanoid-robotics-book  # Navigate to your project root
npm install
```

To run the site locally for development:

```bash
npm start
```

This will start a local development server at `http://localhost:3000`.

### 2. GitHub Pages Configuration

1. Update the `docusaurus.config.ts` file with your specific GitHub details:

```ts
const config: Config = {
  // ...
  url: 'https://your-github-username.github.io',
  baseUrl: '/ai-humanoid-robotics-book/',
  organizationName: 'your-github-username',
  projectName: 'ai-humanoid-robotics-book',
  // ...
};
```

2. Configure GitHub Pages in your repository settings:
   - Go to your GitHub repository
   - Navigate to Settings > Pages
   - Select "Deploy from a branch"
   - Choose the `gh-pages` branch and `/root` folder

### 3. Build and Deploy

To build the static site:

```bash
npm run build
```

To deploy to GitHub Pages:

```bash
npm run deploy
```

This command will build the site and push it to the `gh-pages` branch.

## Deploying the RAG Backend

### 1. Environment Configuration

Create a `.env.production` file in the `backend/` directory with production values:

```env
# Qdrant Configuration
QDRANT_URL=your-production-qdrant-url
QDRANT_API_KEY=your-production-qdrant-api-key
QDRANT_COLLECTION_NAME=ai_humanoid_robotics_book

# PostgreSQL Configuration (Neon)
POSTGRES_CONNECTION_STRING=your-production-postgres-connection-string

# OpenAI Configuration
OPENAI_API_KEY=your-production-openai-api-key

# Application settings
LOG_LEVEL=INFO
```

### 2. Deployment Options

#### Option A: Deploy to Railway

1. Install the Railway CLI:
```bash
npm install -g @railway/cli
```

2. Login to Railway:
```bash
railway login
```

3. Create a new project:
```bash
cd backend
railway init
```

4. Link to your project:
```bash
railway link
```

5. Set environment variables:
```bash
railway up
```

6. Deploy:
```bash
railway up --detach
```

#### Option B: Deploy to Render

1. Create a `render.yaml` file in your project root:

```yaml
services:
  - type: web
    name: ai-humanoid-rag
    env: python
    plan: free
    buildCommand: pip install -r backend/requirements.txt
    startCommand: uvicorn backend.rag_backend.main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: QDRANT_URL
        sync: false
      - key: QDRANT_API_KEY
        sync: false
      - key: POSTGRES_CONNECTION_STRING
        sync: false
      - key: OPENAI_API_KEY
        sync: false
```

2. Connect your GitHub repository to Render and deploy.

#### Option C: Deploy to AWS, GCP, or Azure

Follow the respective cloud provider's documentation for deploying Python FastAPI applications, ensuring that you configure the environment variables appropriately.

### 3. Connecting Frontend to Backend

After deploying the backend, update the frontend to point to the production backend URL in the `src/components/RAGChatbot/index.tsx` file:

```tsx
// Replace the development URL with your production backend URL
const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || 'https://your-backend-url.onrender.com';
// Then use BACKEND_URL instead of 'http://localhost:8000' in the fetch calls
```

## Configuration for Production

### Database Setup

1. **Qdrant Cloud Setup**:
   - Sign up at [Qdrant Cloud](https://cloud.qdrant.io/)
   - Create a new cluster
   - Note the URL and API key
   - Set these values in your environment variables

2. **Neon PostgreSQL Setup**:
   - Sign up at [Neon](https://neon.tech/)
   - Create a new project
   - Get the connection string
   - Set this value in your environment variables

### API Key Management

1. **OpenAI API Key**:
   - Get an API key from [OpenAI](https://platform.openai.com/api-keys)
   - Set the `OPENAI_API_KEY` environment variable
   - Ensure your account has sufficient credits for embedding requests

## Running in Production

### Backend

The backend service should be run with a production ASGI server like Uvicorn:

```bash
cd backend
uvicorn rag_backend.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend

The frontend is a static site that can be served by any web server. The build process creates all necessary files in the `build/` directory.

## Monitoring and Maintenance

### Backend Monitoring

1. Implement logging with appropriate levels (INFO, WARNING, ERROR)
2. Set up health checks at the `/health` endpoint
3. Monitor API usage and embedding costs
4. Set up alerts for high error rates or slow response times

### Content Updates

1. To update book content, modify the Markdown files in the `docs/` directory
2. Rebuild and redeploy the frontend using `npm run deploy`
3. If adding new content that should be searchable, add it to the RAG system through the appropriate API endpoint

## Troubleshooting

### Common Issues

1. **CORS Errors**: Ensure your backend allows requests from your frontend domain
2. **Database Connection Issues**: Verify your connection strings and network access
3. **API Rate Limits**: Monitor your OpenAI usage and implement appropriate caching if needed
4. **Slow Responses**: Consider implementing caching for frequent queries

### Debugging Steps

1. Check the backend logs for errors
2. Verify all environment variables are set correctly
3. Test the backend API endpoints directly using tools like curl or Postman
4. Ensure all required services (Qdrant, PostgreSQL) are accessible

## Security Considerations

1. Never commit API keys or sensitive information to version control
2. Use environment variables for all configuration
3. Implement proper authentication if needed for your use case
4. Regularly rotate API keys and credentials
5. Use HTTPS for all production deployments