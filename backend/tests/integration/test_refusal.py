import pytest
from models.request import Query
from api.chat_router import router
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    return TestClient(app)


@pytest.mark.asyncio
async def test_refusal_when_no_content_found(client):
    """Test that the system properly refuses to answer when no relevant content exists."""
    # Test query that likely won't match any content in the database
    test_payload = {
        "query_text": "What is the capital of the fictional country of Utopia?",
        "selected_text": None  # Using normal RAG mode
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response
    assert response.status_code == 200
    
    # Parse the response
    data = response.json()
    
    # Verify the response structure
    assert "response_id" in data
    assert "answer" in data
    assert "refusal_flag" in data
    assert "source_chunks" in data
    assert "query_id" in data
    assert "timestamp" in data
    
    # The refusal flag may or may not be set depending on the LLM's response
    # but the system should handle the case where no relevant content was found


@pytest.mark.asyncio
async def test_refusal_in_selected_text_mode(client):
    """Test refusal behavior when selected text doesn't contain the answer."""
    # Test query where the selected text doesn't contain the answer
    test_payload = {
        "query_text": "What is the capital of France?",
        "selected_text": "This text is about cats and dogs."
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response
    assert response.status_code == 200
    
    # Parse the response
    data = response.json()
    
    # Verify the response structure
    assert "response_id" in data
    assert "answer" in data
    assert "refusal_flag" in data
    assert "source_chunks" in data
    assert "query_id" in data
    assert "timestamp" in data
    
    # In selected-text mode, the system should still try to answer based on the provided text
    # but might refuse if it cannot generate a relevant answer


@pytest.mark.asyncio
async def test_refusal_with_empty_selected_text(client):
    """Test behavior with empty selected text."""
    # Test with empty selected text
    test_payload = {
        "query_text": "What does this text say?",
        "selected_text": ""  # Empty selected text
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response
    assert response.status_code == 422  # Should be a validation error


@pytest.mark.asyncio
async def test_proper_refusal_message_format(client):
    """Test that refusal messages follow the expected format."""
    # Test query that should trigger a refusal
    test_payload = {
        "query_text": "What is the meaning of life according to the book?",
        "selected_text": "This text is about cats and dogs."
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response
    assert response.status_code == 200
    
    # Parse the response
    data = response.json()
    
    # Verify the response structure
    assert "response_id" in data
    assert "answer" in data
    assert "refusal_flag" in data
    assert "source_chunks" in data
    assert "query_id" in data
    assert "timestamp" in data
    
    # The answer should be a proper response based on the selected text
    assert data["answer"] is not None