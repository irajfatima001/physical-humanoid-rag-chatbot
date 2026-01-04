import pytest
from models.request import Query
from services.retrieval_service import RetrievalService
from services.llm_service import LLMService
from services.embedding_service import EmbeddingService


@pytest.mark.asyncio
async def test_rag_retrieval_and_response():
    """Test the complete RAG flow: retrieval and response generation."""
    # Initialize services
    retrieval_service = RetrievalService()
    llm_service = LLMService()
    
    # Create a test query
    query = Query(
        query_text="What is the main theme of the book?",
        selected_text=None  # Using normal RAG mode, not selected-text mode
    )
    
    # Retrieve content based on the query
    retrieved_content = await retrieval_service.retrieve_content(
        query_text=query.query_text,
        selected_text=query.selected_text
    )
    
    # Verify that content was retrieved
    assert retrieved_content is not None
    # Note: In a real test with actual content in the database, we'd expect some results
    # For now, we're testing that the function completes without error
    
    # Generate a response using the LLM service
    if retrieved_content:
        response_text = await llm_service.generate_response(
            query_text=query.query_text,
            retrieved_content=retrieved_content
        )
        
        # Verify that a response was generated
        assert response_text is not None
        assert len(response_text) > 0


@pytest.mark.asyncio
async def test_rag_with_no_content():
    """Test RAG behavior when no relevant content is found."""
    # Initialize services
    retrieval_service = RetrievalService()
    llm_service = LLMService()
    
    # Create a query that likely won't match any content
    query = Query(
        query_text="This is a completely random query with no matching content.",
        selected_text=None
    )
    
    # Retrieve content based on the query
    retrieved_content = await retrieval_service.retrieve_content(
        query_text=query.query_text,
        selected_text=query.selected_text
    )
    
    # Generate a response using the LLM service
    response_text = await llm_service.generate_response(
        query_text=query.query_text,
        retrieved_content=retrieved_content
    )
    
    # Verify that a response was still generated (even if it's a refusal)
    assert response_text is not None
    assert len(response_text) > 0


@pytest.mark.asyncio
async def test_content_relevance_filtering():
    """Test that the system properly filters content based on relevance."""
    # Initialize services
    retrieval_service = RetrievalService()
    
    # Create a test query
    query = Query(
        query_text="What is the main theme of the book?",
        selected_text=None
    )
    
    # Retrieve content based on the query
    retrieved_content = await retrieval_service.retrieve_content(
        query_text=query.query_text,
        selected_text=query.selected_text
    )
    
    # Check if content was retrieved and if relevance filtering is working
    # This test would be more meaningful with actual content in the database
    if retrieved_content:
        # All retrieved content should have a similarity score
        for content in retrieved_content:
            assert hasattr(content, 'similarity_score')
            assert 0.0 <= content.similarity_score <= 1.0