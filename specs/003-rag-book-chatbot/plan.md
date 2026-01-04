# Implementation Plan: RAG Book Chatbot

**Branch**: `003-rag-book-chatbot` | **Date**: 2026-01-04 | **Spec**: [link to spec.md]
**Input**: Feature specification from `/specs/003-rag-book-chatbot/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

The RAG Book Chatbot is an integrated system that allows users to ask questions about book content and receive answers grounded in the book's content. The system implements Retrieval-Augmented Generation (RAG) architecture with Cohere as the exclusive LLM provider. It supports both full-book retrieval and selected-text mode, with strict hallucination prevention and clear refusal when information is not available in the context.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: FastAPI, Cohere, Qdrant, Neon PostgreSQL, Pydantic
**Storage**: Neon Serverless PostgreSQL for metadata, Qdrant Cloud for vector storage
**Testing**: pytest with unit, integration, and contract tests
**Target Platform**: Linux server (cloud deployment)
**Project Type**: Web application backend
**Performance Goals**: Response time under 5 seconds, 99% accuracy in refusal scenarios
**Constraints**: No OpenAI usage (Cohere only), secrets from .env, selected-text mode bypasses vector search
**Scale/Scope**: Support for book content with up to 10,000 content chunks

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Spec-Driven Development (SDD) First: Following the SpecKit phases as required
- ✅ Retrieval-Augmented Generation (RAG) Architecture: System designed with RAG principles
- ✅ Cohere LLM Provider Only: Plan specifies Cohere as the exclusive LLM provider
- ✅ Technology Stack Compliance: Using FastAPI, Qdrant Cloud, Neon PostgreSQL as required
- ✅ Security and Quality Standards: Secrets loaded from .env, proper error handling planned
- ✅ Deterministic and Grounded Responses: Architecture prevents hallucinations and ensures grounded responses
- ✅ Backend in /backend: Plan specifies backend code in /backend directory as required in plan phase

## Project Structure

### Documentation (this feature)

```text
specs/003-rag-book-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
/backend/
├── main.py                 # FastAPI application entry point
├── config/
│   ├── __init__.py
│   ├── settings.py         # Configuration loader with .env validation
│   └── constants.py        # Application constants
├── models/
│   ├── __init__.py
│   ├── request.py          # Request models (Query, etc.)
│   ├── response.py         # Response models (Response, etc.)
│   └── entities.py         # Core entities (Query, RetrievedContent, etc.)
├── services/
│   ├── __init__.py
│   ├── llm_service.py      # Cohere integration and prompt management
│   ├── retrieval_service.py # Retrieval logic (RAG and selected-text modes)
│   ├── embedding_service.py # Embedding and vector storage operations
│   └── validation_service.py # Input validation and safety checks
├── database/
│   ├── __init__.py
│   ├── postgres_client.py  # Neon PostgreSQL client
│   └── qdrant_client.py    # Qdrant Cloud client
├── api/
│   ├── __init__.py
│   └── chat_router.py      # Chat endpoint implementation
├── utils/
│   ├── __init__.py
│   ├── logger.py           # Logging configuration
│   └── helpers.py          # Utility functions
└── tests/
    ├── unit/
    ├── integration/
    └── contract/
```

**Structure Decision**: Web application backend structure selected with all backend code in /backend directory as required by the plan phase constraints. The structure separates concerns into distinct modules: models for data structures, services for business logic, database for data access, api for endpoints, and utils for common utilities.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [N/A] | [No violations found] | [All constitution requirements met] |

## High-Level Architecture Overview

The RAG Book Chatbot follows a service-oriented architecture with clear separation of concerns:

1. **API Layer**: FastAPI endpoints that handle incoming requests and return responses
2. **Service Layer**: Business logic including retrieval, LLM interaction, and validation
3. **Data Layer**: PostgreSQL for metadata and Qdrant for vector storage
4. **Configuration Layer**: Environment-based settings with fail-fast validation

The system supports two distinct modes of operation:
- Normal RAG mode: Uses vector search to retrieve relevant content from the entire book
- Selected-text mode: Answers questions using only the user-provided text (bypasses vector search)

## Backend Folder Tree

```text
/backend/
├── main.py                 # FastAPI application entry point
├── config/
│   ├── __init__.py
│   ├── settings.py         # Configuration loader with .env validation
│   └── constants.py        # Application constants
├── models/
│   ├── __init__.py
│   ├── request.py          # Request models (Query, etc.)
│   ├── response.py         # Response models (Response, etc.)
│   └── entities.py         # Core entities (Query, RetrievedContent, etc.)
├── services/
│   ├── __init__.py
│   ├── llm_service.py      # Cohere integration and prompt management
│   ├── retrieval_service.py # Retrieval logic (RAG and selected-text modes)
│   ├── embedding_service.py # Embedding and vector storage operations
│   └── validation_service.py # Input validation and safety checks
├── database/
│   ├── __init__.py
│   ├── postgres_client.py  # Neon PostgreSQL client
│   └── qdrant_client.py    # Qdrant Cloud client
├── api/
│   ├── __init__.py
│   └── chat_router.py      # Chat endpoint implementation
├── utils/
│   ├── __init__.py
│   ├── logger.py           # Logging configuration
│   └── helpers.py          # Utility functions
└── tests/
    ├── unit/
    ├── integration/
    └── contract/
```

## Step-by-Step Implementation Plan

### Phase 1: Backend Foundation

1. Set up the project structure in `/backend` directory
2. Implement configuration loader (`config/settings.py`) with environment validation
3. Create data models (`models/request.py`, `models/response.py`, `models/entities.py`)
4. Implement utility functions (`utils/logger.py`, `utils/helpers.py`)
5. Set up the main FastAPI application (`main.py`)
6. Create basic API router (`api/chat_router.py`)
7. Write unit tests for models and utilities

### Phase 2: Data Layer Implementation

1. Implement PostgreSQL client (`database/postgres_client.py`) for metadata storage
2. Implement Qdrant client (`database/qdrant_client.py`) for vector storage
3. Create embedding service (`services/embedding_service.py`) to handle content chunking and vectorization
4. Implement data validation and safety checks
5. Write integration tests for database operations

### Phase 3: Retrieval Layer

1. Implement retrieval service (`services/retrieval_service.py`) with dual-mode logic:
   - Normal RAG mode: Vector search through book content
   - Selected-text mode: Direct use of provided text
2. Implement content chunk tracking for source awareness
3. Add error handling for unavailable vector database
4. Write unit tests for retrieval logic

### Phase 4: LLM Integration

1. Implement LLM service (`services/llm_service.py`) with Cohere client
2. Create prompt templates and management system
3. Implement hallucination prevention logic
4. Add refusal behavior when no relevant content exists
5. Write tests for LLM interactions and refusal scenarios

### Phase 5: API Layer & Validation

1. Complete chat endpoint implementation in `api/chat_router.py`
2. Implement request validation using Pydantic models
3. Add comprehensive error handling and response formatting
4. Implement health check endpoint
5. Write contract tests for API endpoints

### Phase 6: Validation & Safety

1. Integrate all components and perform end-to-end testing
2. Implement observability (logging, metrics)
3. Add security measures and input sanitization
4. Performance testing to meet 5-second response goal
5. Final validation against success criteria

## Risk Mitigation Notes

1. **Vector Database Availability**: Implement fallback mechanisms and clear error messages when Qdrant is unavailable
2. **Cohere API Limits**: Plan for rate limiting and implement appropriate retry mechanisms
3. **Content Scale**: Design the system to handle up to 10,000 content chunks efficiently
4. **Hallucination Prevention**: Rigorous testing to ensure zero hallucinations as per requirements
5. **Selected-Text Mode**: Strict validation to ensure this mode completely bypasses vector search

## sp.implement Readiness Checklist

- [ ] All backend code will be placed in `/backend` directory
- [ ] No Python files at repository root
- [ ] FastAPI application entry point at `/backend/main.py`
- [ ] Configuration loads secrets from `.env` file at repository root
- [ ] Fail-fast behavior implemented for missing environment variables
- [ ] Cohere is the exclusive LLM provider (no OpenAI usage)
- [ ] Selected-text mode bypasses vector search entirely
- [ ] All functional requirements from spec are addressed
- [ ] Success criteria are measurable and achievable
- [ ] Error handling covers all specified scenarios
- [ ] Tests cover unit, integration, and contract levels
- [ ] Performance goals (5-second responses) are achievable
- [ ] No new requirements invented beyond the specification
