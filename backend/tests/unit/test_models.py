import pytest
from backend.models.request import Query
from backend.models.response import Response
from backend.models.entities import RetrievedContent
from backend.config import constants as consts


def test_query_model_valid():
    """Test creating a valid Query model."""
    query = Query(
        query_text="What is the main theme of this book?",
        selected_text="The main theme is the struggle between good and evil."
    )
    
    assert query.query_text == "What is the main theme of this book?"
    assert query.selected_text == "The main theme is the struggle between good and evil."


def test_query_model_validation_short_query():
    """Test that Query model rejects queries that are too short."""
    with pytest.raises(ValueError, match=consts.ERROR_SHORT_QUERY):
        Query(query_text="Hi")


def test_query_model_validation_empty_query():
    """Test that Query model rejects empty queries."""
    with pytest.raises(ValueError, match=consts.ERROR_EMPTY_QUERY):
        Query(query_text="")


def test_query_model_validation_long_query():
    """Test that Query model rejects queries that are too long."""
    long_query = "A" * (consts.MAX_QUERY_LENGTH + 1)
    with pytest.raises(ValueError, match=consts.ERROR_LONG_QUERY):
        Query(query_text=long_query)


def test_query_model_validation_short_selected_text():
    """Test that Query model rejects selected text that is too short."""
    with pytest.raises(ValueError, match=consts.ERROR_SHORT_SELECTED_TEXT):
        Query(
            query_text="What is this?",
            selected_text="Hi"
        )


def test_response_model_creation():
    """Test creating a Response model."""
    response = Response(
        answer="This is the answer to your question.",
        refusal_flag=False,
        query_id="test-query-id"
    )
    
    assert response.answer == "This is the answer to your question."
    assert response.refusal_flag is False
    assert response.query_id == "test-query-id"
    assert len(response.response_id) > 0  # Should have auto-generated ID
    assert response.timestamp is not None


def test_retrieved_content_model():
    """Test creating a RetrievedContent model."""
    content = RetrievedContent(
        text="This is some book content.",
        source_document="chapter1.txt",
        similarity_score=0.85
    )
    
    assert content.text == "This is some book content."
    assert content.source_document == "chapter1.txt"
    assert content.similarity_score == 0.85
    assert len(content.content_id) > 0  # Should have auto-generated ID