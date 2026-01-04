# Data Model: RAG Book Chatbot

## Core Entities

### Query
- **Description**: A user's question about the book content
- **Fields**:
  - `query_text` (string): The user's question
  - `selected_text` (string, optional): Text selected by the user for focused queries
  - `user_id` (string, optional): Identifier for the user (if authentication is implemented later)
  - `timestamp` (datetime): When the query was submitted

### RetrievedContent
- **Description**: Chunks of book content retrieved based on vector similarity to the user's query
- **Fields**:
  - `content_id` (string): Unique identifier for the content chunk
  - `text` (string): The actual content text
  - `source_document` (string): Reference to the original document/chapter
  - `page_number` (integer, optional): Page number if applicable
  - `similarity_score` (float): Score representing similarity to the query
  - `metadata` (dict): Additional metadata about the content chunk

### Response
- **Description**: The chatbot's answer to the user's query
- **Fields**:
  - `response_id` (string): Unique identifier for the response
  - `answer` (string): The chatbot's answer to the query
  - `refusal_flag` (boolean): Indicates if the chatbot refused to answer
  - `refusal_reason` (string, optional): Explanation for refusal if applicable
  - `source_chunks` (list of RetrievedContent): List of content chunks used to generate the response
  - `timestamp` (datetime): When the response was generated
  - `query_id` (string): Reference to the original query

### EnvironmentConfig
- **Description**: Configuration settings loaded from environment variables
- **Fields**:
  - `cohere_api_key` (string): API key for Cohere service
  - `qdrant_url` (string): URL for Qdrant vector database
  - `qdrant_api_key` (string): API key for Qdrant service
  - `neon_database_url` (string): Connection string for Neon PostgreSQL
  - `debug_mode` (boolean): Flag to enable/disable debug logging

## Relationships

### Query → Response
- One-to-one relationship: Each query generates one response
- Implemented via `query_id` field in Response entity

### Response → RetrievedContent
- One-to-many relationship: A response can reference multiple content chunks
- Implemented via `source_chunks` field in Response entity

## Validation Rules

### Query Validation
- `query_text` must not be empty or contain only whitespace
- `selected_text` if provided, must be at least 10 characters long
- `query_text` length must be between 10 and 1000 characters

### RetrievedContent Validation
- `text` must not be empty
- `similarity_score` must be between 0 and 1
- `content_id` must be unique within the system

### Response Validation
- If `refusal_flag` is true, `answer` must be empty
- If `refusal_flag` is false, `answer` must not be empty
- `source_chunks` must not be empty when `refusal_flag` is false

## State Transitions

### Query States
- `PENDING`: Query received, awaiting processing
- `PROCESSING`: Query is being processed by the system
- `COMPLETED`: Response has been generated
- `FAILED`: An error occurred during processing

### Response States
- `GENERATED`: Response has been created but not yet returned to user
- `DELIVERED`: Response has been sent to the user
- `FLAGGED`: Response has been flagged for review (in case of potential hallucination)

## API Endpoints

### POST /chat
- **Request**: Query object
- **Response**: Response object
- **Description**: Process a user query and return an appropriate response

### GET /health
- **Request**: None
- **Response**: Health status object
- **Description**: Check the health status of the service