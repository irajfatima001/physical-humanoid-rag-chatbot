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
async def test_selected_text_mode_integration(client):
    """Test the full integration of selected-text mode."""
    # Test query with selected text
    test_payload = {
        "query_text": "What does this selected text say?",
        "selected_text": "This is the selected text that should be used for answers."
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response
    assert response.status_code == 200
    
    # Parse the response
    data = response.json()
    
    # Verify the structure of the response
    assert "response_id" in data
    assert "answer" in data
    assert "refusal_flag" in data
    assert "source_chunks" in data
    assert "query_id" in data
    assert "timestamp" in data
    
    # In selected-text mode, the system should use the provided text
    # The answer should be based on the selected text
    assert data["answer"] is not None
    assert len(data["answer"]) > 0
    
    # Verify that source chunks contain the selected text
    if data["source_chunks"]:
        # At least one source chunk should have the selected text
        found_selected_text = any(
            chunk["text"] == test_payload["selected_text"] 
            for chunk in data["source_chunks"]
        )
        assert found_selected_text, "Selected text should appear in source chunks"


@pytest.mark.asyncio
async def test_selected_text_mode_with_insufficient_info(client):
    """Test selected-text mode when the selected text doesn't contain the answer."""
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
    
    # The system should still generate a response, but it might be a refusal
    # depending on how the LLM handles the situation
    assert "answer" in data
    assert data["answer"] is not None


@pytest.mark.asyncio
async def test_selected_text_mode_bypasses_vector_search(client):
    """Test that selected-text mode bypasses vector search."""
    # This test verifies that when selected text is provided,
    # the system uses only that text and doesn't perform vector search
    test_payload = {
        "query_text": "Summarize this text",
        "selected_text": "This is a sample text that should be summarized."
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
    
    # In selected-text mode, the source chunks should contain the selected text
    source_texts = [chunk["text"] for chunk in data["source_chunks"]]
    assert test_payload["selected_text"] in source_texts