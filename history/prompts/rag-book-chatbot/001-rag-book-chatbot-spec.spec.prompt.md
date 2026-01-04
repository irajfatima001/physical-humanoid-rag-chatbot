---
id: 1
title: rag-book-chatbot-spec
stage: spec
date: 2026-01-04
surface: agent
model: Qwen
feature: rag-book-chatbot
branch: 003-rag-book-chatbot
user: user
command: /sp.specify
labels: [spec, rag, chatbot]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- specs/003-rag-book-chatbot/spec.md
- specs/003-rag-book-chatbot/checklists/requirements.md
tests:
[]
---

## Prompt

```
You are now entering the sp.specify phase of Spec-Driven Development (SpecKit). You MUST strictly follow the previously approved constitution. Do NOT write implementation code in this phase. ──────────────────────────────────────── OBJECTIVE OF THIS PHASE ──────────────────────────────────────── Produce a complete, unambiguous, and testable specification for an Integrated Retrieval-Augmented Generation (RAG) Chatbot embedded inside a published book interface. ──────────────────────────────────────── CRITICAL STRUCTURAL RULE (NON-NEGOTIABLE) ──────────────────────────────────────── • ALL backend-related work MUST live inside a `/backend` folder. • No Python files may exist at the repository root. • No backend logic may be placed in frontend, docs, or UI folders. • FastAPI app, services, retrieval logic, database access, and config MUST be implemented only inside `/backend`. Violating this rule is considered a specification failure. ──────────────────────────────────────── FUNCTIONAL REQUIREMENTS ──────────────────────────────────────── 1. Chatbot Capabilities - Users can ask questions about the book content. - The chatbot retrieves relevant content using vector search. - The chatbot generates answers strictly from retrieved content. 2. Selected-Text Mode (CRITICAL) - If user-selected text is provided: • Ignore full-book retrieval completely. • Answer ONLY using the selected text. • Vector database access is forbidden in this mode. 3. Hallucination Control - If no relevant content exists: • The chatbot MUST refuse to answer. - No external or pretrained knowledge may be used. 4. Source Awareness - The system must internally track content chunks used to generate responses. ──────────────────────────────────────── NON-FUNCTIONAL REQUIREMENTS ──────────────────────────────────────── 1. Security - All secrets MUST be loaded from a `.env` file located at project root. - No hardcoded secrets or fallback values are allowed. - Required environment variables include: • COHERE_API_KEY • QDRANT_URL • QDRANT_API_KEY • NEON_DATABASE_URL 2. Reliability - Backend must fail fast if configuration is invalid. - Clear error messages are required for missing env vars. 3. Performance - Retrieval and generation must be modular and separable. ──────────────────────────────────────── SYSTEM CONSTRAINTS ──────────────────────────────────────── • LLM Provider: Cohere ONLY • OpenAI APIs: STRICTLY PROHIBITED • Backend Framework: FastAPI (Python) • Vector Store: Qdrant Cloud (Free Tier) • Database: Neon Serverless PostgreSQL • Architecture Pattern: RAG • Development Assistant: Qwen • Backend location: `/backend` ONLY ──────────────────────────────────────── DATA FLOW (BACKEND FOCUSED) ──────────────────────────────────────── 1. Request enters FastAPI endpoint inside `/backend` 2. Backend validates input 3. Backend determines selected-text vs RAG mode 4. Backend retrieves or prepares context 5. Backend calls Cohere LLM 6. Backend returns grounded response ──────────────────────────────────────── API CONTRACT (HIGH LEVEL) ──────────────────────────────────────── • POST /chat - Input: • query_text • selected_text (optional) - Output: • answer • refusal_flag • GET /health ──────────────────────────────────────── ERROR HANDLING ──────────────────────────────────────── • Invalid request → 400 • Missing config → startup failure • No relevant content → refusal response • Backend exception → controlled 500 ──────────────────────────────────────── DELIVERABLES ──────────────────────────────────────── You must produce: 1. A full backend-focused specification 2. Clear backend folder responsibility 3. Acceptance criteria per feature 4. Readiness confirmation for sp.plan You must NOT: • Write code • Place files outside `/backend` • Assume secrets exist outside `.env` • Suggest OpenAI usage Proceed carefully and produce the complete specification.
```

## Response snapshot

A complete specification for the RAG Book Chatbot has been created at specs/003-rag-book-chatbot/spec.md. The specification includes:

1. User Scenarios & Testing with three prioritized user stories:
   - P1: Ask Questions About Book Content
   - P2: Use Selected Text Mode
   - P3: Receive Clear Refusals When Information is Unavailable

2. Functional Requirements (13 specific requirements covering all aspects of the RAG chatbot functionality)

3. Key Entities (Query, RetrievedContent, Response, EnvironmentConfig)

4. Success Criteria (5 measurable outcomes)

The specification adheres to all requirements from the constitution, including:
- Using Cohere as the exclusive LLM provider
- Implementing RAG architecture
- Preventing hallucinations
- Handling selected-text mode correctly
- Loading secrets from environment variables
- Following proper error handling procedures

A quality checklist has also been created at specs/003-rag-book-chatbot/checklists/requirements.md to validate the specification completeness.

## Outcome

- ✅ Impact: Created complete specification for RAG Chatbot feature
- 🧪 Tests: No tests run in specification phase
- 📁 Files: Created spec.md and requirements checklist
- 🔁 Next prompts: /sp.plan
- 🧠 Reflection: Specification successfully created following all requirements

## Evaluation notes (flywheel)

- Failure modes observed: None observed
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to planning phase