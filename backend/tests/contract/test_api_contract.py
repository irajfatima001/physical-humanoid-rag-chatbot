import pytest
from fastapi.testclient import TestClient
from main import app
import json


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    return TestClient(app)


def test_chat_endpoint_contract(client):
    """Test that the /chat endpoint follows the API contract."""
    # Test payload following the API specification
    test_payload = {
        "query_text": "What is the main theme of this book?",
        "selected_text": "Optional text selected by the user"
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response status
    assert response.status_code == 200
    
    # Parse the response
    data = response.json()
    
    # Verify the response structure matches the API contract
    assert "response_id" in data
    assert "answer" in data
    assert "refusal_flag" in data
    assert "source_chunks" in data
    assert "query_id" in data
    assert "timestamp" in data
    
    # Verify data types match the contract
    assert isinstance(data["response_id"], str)
    assert isinstance(data["answer"], str)
    assert isinstance(data["refusal_flag"], bool)
    assert isinstance(data["source_chunks"], list)
    assert isinstance(data["query_id"], str)
    assert isinstance(data["timestamp"], str)  # ISO format datetime string
    
    # Verify optional fields
    if "refusal_reason" in data:
        assert isinstance(data["refusal_reason"], (str, type(None)))


def test_chat_endpoint_contract_without_selected_text(client):
    """Test that the /chat endpoint works without selected_text."""
    # Test payload without selected_text
    test_payload = {
        "query_text": "What is the main theme of this book?"
        # selected_text is optional, so we don't include it
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response status
    assert response.status_code == 200
    
    # Parse the response
    data = response.json()
    
    # Verify the response structure matches the API contract
    assert "response_id" in data
    assert "answer" in data
    assert "refusal_flag" in data
    assert "source_chunks" in data
    assert "query_id" in data
    assert "timestamp" in data


def test_health_endpoint_contract(client):
    """Test that the /health endpoint follows the API contract."""
    # Send the request to the health endpoint
    response = client.get("/health")
    
    # Verify the response status
    assert response.status_code == 200
    
    # Parse the response
    data = response.json()
    
    # Verify the response structure matches the API contract
    assert "status" in data
    assert "timestamp" in data
    
    # Verify data types match the contract
    assert isinstance(data["status"], str)
    assert isinstance(data["timestamp"], str)  # ISO format datetime string
    
    # Verify the status is one of the expected values
    assert data["status"] in ["healthy", "unhealthy"]
    
    # Verify optional details field if present
    if "details" in data:
        assert isinstance(data["details"], dict)


def test_chat_endpoint_error_handling(client):
    """Test error handling for invalid requests to /chat."""
    # Test with empty query_text (should fail validation)
    invalid_payload = {
        "query_text": "",  # Empty query text should fail validation
        "selected_text": "Some text"
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=invalid_payload)
    
    # Verify the response status is an error
    assert response.status_code in [400, 422]  # Validation error


def test_chat_endpoint_long_query(client):
    """Test the /chat endpoint with a very long query."""
    # Test with a very long query text
    long_query = "A" * 1001  # More than the max allowed length
    test_payload = {
        "query_text": long_query
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response status is an error for too long query
    assert response.status_code in [400, 422]  # Validation error


def test_chat_endpoint_short_selected_text(client):
    """Test the /chat endpoint with very short selected text."""
    # Test with very short selected text (should fail validation)
    test_payload = {
        "query_text": "What does this say?",
        "selected_text": "Hi"  # Too short, should fail validation
    }
    
    # Send the request to the chat endpoint
    response = client.post("/chat", json=test_payload)
    
    # Verify the response status is an error
    assert response.status_code in [400, 422]  # Validation error