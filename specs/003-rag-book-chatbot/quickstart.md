# Quickstart Guide: RAG Book Chatbot

## Prerequisites

- Python 3.11+
- pip package manager
- Git
- Access to Cohere API
- Access to Qdrant Cloud (Free Tier)
- Access to Neon Serverless PostgreSQL

## Environment Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the repository root with the following variables:
   ```env
   COHERE_API_KEY=your_cohere_api_key
   QDRANT_URL=your_qdrant_cluster_url
   QDRANT_API_KEY=your_qdrant_api_key
   NEON_DATABASE_URL=your_neon_database_connection_string
   DEBUG_MODE=false
   ```

## Running the Application

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Start the FastAPI application:
   ```bash
   uvicorn main:app --reload
   ```

3. The application will be available at `http://localhost:8000`

## API Usage

### Chat Endpoint

Send a POST request to `/chat` with the following JSON payload:

```json
{
  "query_text": "What is the main theme of this book?",
  "selected_text": "Optional text selected by the user"
}
```

If `selected_text` is provided, the system will operate in selected-text mode and ignore the broader book context.

### Health Check

Send a GET request to `/health` to check the service status.

## Testing

Run the test suite with pytest:

```bash
cd backend
pytest
```

To run specific test types:
- Unit tests: `pytest tests/unit/`
- Integration tests: `pytest tests/integration/`
- Contract tests: `pytest tests/contract/`

## Implementation Details

### Architecture

The RAG Book Chatbot follows a service-oriented architecture with clear separation of concerns:

1. **API Layer**: FastAPI endpoints that handle incoming requests and return responses
2. **Service Layer**: Business logic including retrieval, LLM interaction, and validation
3. **Data Layer**: PostgreSQL for metadata and Qdrant for vector storage
4. **Configuration Layer**: Environment-based settings with fail-fast validation

### Core Components

- `retrieval_service.py`: Handles content retrieval in both RAG and selected-text modes
- `llm_service.py`: Manages interactions with the Cohere LLM
- `embedding_service.py`: Handles content embedding and vector storage operations
- `validation_service.py`: Provides input validation and safety checks
- `qdrant_client.py`: Client for interacting with the Qdrant vector database
- `postgres_client.py`: Client for interacting with the Neon PostgreSQL database

### Dual-Mode Operation

The system supports two distinct modes of operation:
- **Normal RAG mode**: Uses vector search to retrieve relevant content from the entire book
- **Selected-text mode**: Answers questions using only the user-provided text (bypasses vector search)

## Development

### Adding Book Content

To add book content for the RAG system:

1. Prepare your book content as text chunks
2. Use the embedding service to create vector representations
3. Store the vectors in Qdrant for retrieval

### Configuration

All configuration is loaded from environment variables. To add new configuration options:

1. Add the variable to your `.env` file
2. Update the `config/settings.py` to include the new variable
3. Add validation if necessary

## Troubleshooting

### Common Issues

- **Environment variables not loaded**: Ensure your `.env` file is in the repository root and contains all required variables
- **Cohere API errors**: Verify your API key is correct and you have sufficient quota
- **Qdrant connection errors**: Check your Qdrant URL and API key
- **Database connection errors**: Verify your Neon database URL and credentials

### Logs

Check the application logs for detailed error information. The application uses structured logging that can be configured in `utils/logger.py`.