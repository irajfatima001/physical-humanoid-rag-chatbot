import pytest
import sys
import os
# Add the backend directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from unittest.mock import AsyncMock, MagicMock
from backend.services.retrieval_service import RetrievalService
from backend.models.entities import RetrievedContent


@pytest.mark.asyncio
async def test_retrieve_content_with_selected_text():
    """Test that retrieval service properly handles selected-text mode."""
    # Initialize the service
    service = RetrievalService()
    
    # Mock the embedding service to avoid actual embedding calls
    service.embedding_service = AsyncMock()
    
    # Test with selected text
    query_text = "What does this text say?"
    selected_text = "This is the selected text that should be used for answers."
    
    # Call the retrieve_content method
    result = await service.retrieve_content(
        query_text=query_text,
        selected_text=selected_text
    )
    
    # Verify that the result contains the selected text as the only content
    assert len(result) == 1
    assert isinstance(result[0], RetrievedContent)
    assert result[0].text == selected_text
    assert result[0].source_document == "selected_text"
    assert result[0].similarity_score == 1.0  # Perfect match for selected text
    assert result[0].metadata == {"source": "user_selected"}


@pytest.mark.asyncio
async def test_retrieve_content_without_selected_text():
    """Test that retrieval service uses RAG mode when no selected text is provided."""
    # Initialize the service
    service = RetrievalService()
    
    # Mock the embedding service to return some dummy content
    mock_content = [
        RetrievedContent(
            text="This is some relevant content from the book.",
            source_document="chapter1.txt",
            similarity_score=0.85
        )
    ]
    service.embedding_service = AsyncMock()
    service.embedding_service.search_similar_content = AsyncMock(return_value=mock_content)
    
    # Test without selected text (normal RAG mode)
    query_text = "What is the main theme of the book?"
    
    # Call the retrieve_content method
    result = await service.retrieve_content(
        query_text=query_text,
        selected_text=None
    )
    
    # Verify that the embedding service was called (RAG mode)
    service.embedding_service.search_similar_content.assert_called_once_with(query_text)
    
    # Verify the result
    assert len(result) == 1
    assert result[0].text == "This is some relevant content from the book."
    assert result[0].source_document == "chapter1.txt"
    assert result[0].similarity_score == 0.85


@pytest.mark.asyncio
async def test_retrieve_content_error_handling():
    """Test that retrieval service handles errors gracefully."""
    # Initialize the service
    service = RetrievalService()
    
    # Mock the embedding service to raise an exception
    service.embedding_service = AsyncMock()
    service.embedding_service.search_similar_content = AsyncMock(side_effect=Exception("Database error"))
    
    # Test without selected text (normal RAG mode)
    query_text = "What is the main theme of the book?"
    
    # Call the retrieve_content method
    result = await service.retrieve_content(
        query_text=query_text,
        selected_text=None
    )
    
    # Verify that an empty list is returned when an error occurs
    assert result == []


@pytest.mark.asyncio
async def test_is_content_relevant():
    """Test the is_content_relevant method."""
    # Initialize the service
    service = RetrievalService()

    # Create some test content
    high_similarity_content = RetrievedContent(
        text="High similarity content",
        source_document="doc1",
        similarity_score=0.9
    )

    low_similarity_content = RetrievedContent(
        text="Low similarity content",
        source_document="doc2",
        similarity_score=0.1
    )

    # Test with high similarity content
    result = await service.is_content_relevant(
        "test query",
        [high_similarity_content],
        threshold=0.5
    )
    assert result is True

    # Test with low similarity content
    result = await service.is_content_relevant(
        "test query",
        [low_similarity_content],
        threshold=0.5
    )
    assert result is False

    # Test with mixed content
    result = await service.is_content_relevant(
        "test query",
        [low_similarity_content, high_similarity_content],
        threshold=0.5
    )
    assert result is True

    # Test with empty content list
    result = await service.is_content_relevant(
        "test query",
        [],
        threshold=0.5
    )
    assert result is False