# Enterprise AI Assistant

Enterprise AI Assistant is a FastAPI-based application for uploading documents, indexing them into a vector store, and answering questions from the indexed content using an LLM.

## Overview

The system combines:
- FastAPI for the API layer
- SQLAlchemy for database access
- JWT-based authentication
- PDF text extraction and document chunking
- Embedding generation and FAISS-based retrieval
- Gemini-powered chat responses with source references

## Main Features

- User registration and authentication
- Document upload and storage
- PDF parsing and text extraction
- Chunking and embedding of document content
- Semantic search over indexed documents
- Question answering grounded in retrieved document chunks

## Project Structure

- app/api: API routes for authentication, documents, search, and chat
- app/services: business logic for documents, chat, indexing, retrieval, and auth
- app/ai: chunking, parsing, embeddings, vector store, and LLM integration
- app/models and app/schemas: database models and request/response schemas
- app/core: shared configuration and security helpers
- uploads/: uploaded files
- index/: FAISS index files
- logs/: application logs

## Requirements

- Python 3.10+
- pip

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a .env file in the project root with values such as:

```env
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

DATABASE_URL=sqlite:///./app.db
GEMINI_API_KEY=your-gemini-api-key
GEMINI_MODEL=gemini-2.5-flash

APP_NAME=Enterprise AI Assistant
DEBUG=true
```

## Database Setup

If migrations are configured, initialize the database with:

```bash
alembic upgrade head
```

## Running the Application

Start the FastAPI server with:

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- http://127.0.0.1:8000

## API Endpoints

- POST /auth/register - register a new user
- POST /auth/login - authenticate and receive a token
- POST /documents/upload - upload a document
- GET /documents - list uploaded documents
- POST /search - search indexed document content
- POST /chat - ask a question about uploaded documents

## Example Usage

1. Register a user or log in.
2. Upload a PDF document.
3. Ask a question through the chat endpoint.
4. The app will retrieve relevant chunks and generate an answer.

## Notes

- Uploaded documents are stored in the uploads directory.
- Vector indexes are stored in the index directory.
- The current implementation uses a FAISS vector store and Gemini for response generation.
