<!--
Sync Impact Report:
- Version change: N/A → 1.0.0
- Modified principles: N/A (initial constitution)
- Added sections: All principles and sections for RAG Chatbot project
- Removed sections: N/A
- Templates requiring updates: N/A
- Follow-up TODOs: None
-->

# RAG Chatbot for Published Book Interface Constitution

## Core Principles

### Spec-Driven Development (SDD) First
Every feature starts with a specification; All development follows the SpecKit phases (spec, plan, tasks, red, green, refactor); No implementation without prior specification and planning

### Retrieval-Augmented Generation (RAG) Architecture
All responses must be grounded in retrieved book content; No hallucinations allowed; Strict adherence to source material; Clear refusal when information is not available in context

### Cohere LLM Provider Only
Use Cohere as the exclusive LLM provider; No OpenAI APIs allowed; All LLM interactions must go through Cohere's API; OpenAI SDKs and keys are strictly forbidden

### Technology Stack Compliance
Backend: FastAPI (Python); Vector Database: Qdrant Cloud (Free Tier); Relational Database: Neon Serverless PostgreSQL; All backend code in /src directory with entry point at src/main.py

### Security and Quality Standards
All API keys via environment variables; No secrets in code; Proper error handling and logging; Scalable, testable, and cloud-ready design

### Deterministic and Grounded Responses
Responses must be deterministic and based only on provided context; When user provides selected text, ignore full-book retrieval; Answer strictly from selected text; Clear and polite refusal when relevant content is not found

## Additional Constraints

All backend source code must reside inside a /src directory; FastAPI application entry point must be src/main.py; No extra executable Python files at repository root; Clear separation of layers: API, Retrieval, Embedding & vector storage, LLM orchestration

## Development Workflow

Follow SpecKit phases strictly in order: constitution, specify, plan, tasks, red, green, refactor; Ask clarifying questions only if absolutely necessary; Do not skip any SpecKit phase; Do not assume unstated requirements; Do not write code until specification phase

## Governance
Constitution supersedes all other practices; Amendments require documentation and approval; All development must verify compliance with SDD principles; All API keys must be via environment variables; No OpenAI SDKs or keys allowed

**Version**: 1.0.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-04
