import pytest
import sys
import os
# Add the backend directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from unittest.mock import AsyncMock
from backend.services.validation_service import ValidationService
from backend.models.entities import RetrievedContent


def test_validate_response_content_with_no_relevant_content():
    """Test validation when no relevant content is provided."""
    # Initialize the service
    service = ValidationService()
    
    # Test with no retrieved content
    query_text = "What is the capital of France?"
    retrieved_content = []
    generated_answer = "Paris is the capital of France."
    
    # Validate the response
    result = service.validate_response_content(
        query_text, retrieved_content, generated_answer
    )
    
    # Verify that refusal is needed when no content is available
    assert result['refusal_needed'] is True
    assert result['message'] is not None


def test_validate_response_content_with_relevant_content():
    """Test validation when relevant content is provided."""
    # Initialize the service
    service = ValidationService()
    
    # Create some relevant content
    retrieved_content = [
        RetrievedContent(
            text="Paris is the capital of France.",
            source_document="geography.txt",
            similarity_score=0.9
        )
    ]
    query_text = "What is the capital of France?"
    generated_answer = "Paris is the capital of France."
    
    # Validate the response
    result = service.validate_response_content(
        query_text, retrieved_content, generated_answer
    )
    
    # Verify that refusal is not needed when relevant content exists
    assert result['refusal_needed'] is False
    assert result['is_valid'] is True


def test_check_for_hallucinations():
    """Test hallucination detection."""
    # Initialize the service
    service = ValidationService()
    
    # Test with a simple answer and content
    generated_answer = "Paris is the capital of France."
    source_content = [
        RetrievedContent(
            text="Paris is the capital of France.",
            source_document="geography.txt",
            similarity_score=0.9
        )
    ]
    
    # Check for hallucinations
    has_hallucinations = service.check_for_hallucinations(
        generated_answer, source_content
    )
    
    # For now, this method returns False (no hallucinations detected)
    # as the implementation is simplified
    assert has_hallucinations is False


def test_should_refuse_answer():
    """Test the refusal logic."""
    # Initialize the service
    service = ValidationService()
    
    # Test with no retrieved content
    query_text = "What is the capital of France?"
    retrieved_content = []
    
    should_refuse, reason = service.should_refuse_answer(
        query_text, retrieved_content
    )
    
    # Should refuse when no content is available
    assert should_refuse is True
    assert reason is not None
    
    # Test with retrieved content
    retrieved_content = [
        RetrievedContent(
            text="Paris is the capital of France.",
            source_document="geography.txt",
            similarity_score=0.9
        )
    ]
    
    should_refuse, reason = service.should_refuse_answer(
        query_text, retrieved_content
    )
    
    # Should not refuse when content is available
    assert should_refuse is False
    assert reason == ""