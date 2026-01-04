# Research Summary: RAG Book Chatbot

## Decision: Technology Stack Selection
**Rationale**: Selected FastAPI, Cohere, Qdrant, and Neon PostgreSQL based on project requirements and constraints. FastAPI provides excellent async support and automatic API documentation. Cohere was mandated by the constitution. Qdrant is a purpose-built vector database that supports the RAG architecture. Neon PostgreSQL provides serverless scalability for metadata storage.

## Decision: Architecture Pattern
**Rationale**: Chose a service-oriented architecture with clear separation of concerns to ensure maintainability, testability, and scalability. This pattern aligns with the requirement for clear separation of layers (API, Retrieval, Embedding & vector storage, LLM orchestration).

## Decision: Dual-Mode Operation
**Rationale**: Implemented two distinct operational modes (normal RAG and selected-text) to satisfy the functional requirements. The selected-text mode completely bypasses vector search to ensure answers are based only on the provided text, meeting the strict requirements in the specification.

## Decision: Configuration Management
**Rationale**: Implemented centralized configuration loading with fail-fast behavior for missing environment variables. This approach ensures security (no hardcoded secrets) and reliability (clear error messages for missing configuration).

## Decision: Error Handling Strategy
**Rationale**: Designed comprehensive error handling to address all specified scenarios: invalid requests (400), missing configuration (startup failure), no relevant content (refusal response), and backend exceptions (controlled 500). This ensures the system meets the reliability requirements.

## Decision: Testing Strategy
**Rationale**: Adopted a multi-tier testing approach (unit, integration, contract) to ensure quality and reliability. This strategy verifies individual components, their interactions, and API contract compliance, supporting the zero-hallucination requirement.

## Alternatives Considered

### Alternative: OpenAI vs Cohere
- **Considered**: Using OpenAI's GPT models
- **Rejected**: Constitution mandates Cohere only; OpenAI usage is strictly forbidden

### Alternative: Single Database vs Dual Storage
- **Considered**: Using only PostgreSQL for all data storage
- **Rejected**: PostgreSQL is not optimized for vector similarity searches required by RAG architecture; Qdrant provides better performance for this use case

### Alternative: Monolithic vs Service Architecture
- **Considered**: Implementing as a single monolithic application
- **Rejected**: Service architecture provides better separation of concerns, aligning with the specification's requirement for clear layer separation