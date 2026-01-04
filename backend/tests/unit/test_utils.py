import pytest
import sys
import os
# Add the backend directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.utils.helpers import sanitize_input, calculate_similarity_score, filter_relevant_chunks, truncate_text, validate_environment_variables
from backend.models.entities import RetrievedContent


def test_sanitize_input_removes_script_tags():
    """Test that sanitize_input removes script tags."""
    malicious_input = '<script>alert("xss")</script>Hello World'
    sanitized = sanitize_input(malicious_input)
    assert "<script>" not in sanitized
    assert "Hello World" in sanitized


def test_sanitize_input_removes_javascript():
    """Test that sanitize_input removes javascript: protocol."""
    malicious_input = 'javascript:alert("xss"); Hello World'
    sanitized = sanitize_input(malicious_input)
    assert "javascript:" not in sanitized.lower()
    assert "Hello World" in sanitized


def test_calculate_similarity_score():
    """Test the similarity score calculation."""
    text1 = "The quick brown fox"
    text2 = "The quick brown fox"
    score = calculate_similarity_score(text1, text2)
    assert score == 1.0  # Identical texts should have 100% similarity


def test_calculate_similarity_score_different():
    """Test the similarity score calculation with different texts."""
    text1 = "The quick brown fox"
    text2 = "A slow white cat"
    score = calculate_similarity_score(text1, text2)
    assert 0.0 <= score < 1.0  # Different texts should have some similarity but less than 100%


def test_calculate_similarity_score_empty():
    """Test the similarity score calculation with empty texts."""
    score = calculate_similarity_score("", "")
    assert score == 0.0  # Empty texts should have 0% similarity


def test_filter_relevant_chunks():
    """Test filtering content chunks based on similarity threshold."""
    chunks = [
        RetrievedContent(text="Content 1", source_document="doc1", similarity_score=0.8),
        RetrievedContent(text="Content 2", source_document="doc2", similarity_score=0.2),
        RetrievedContent(text="Content 3", source_document="doc3", similarity_score=0.9)
    ]
    
    filtered = filter_relevant_chunks(chunks, threshold=0.5)
    assert len(filtered) == 2  # Only chunks with score >= 0.5
    assert all(chunk.similarity_score >= 0.5 for chunk in filtered)


def test_truncate_text():
    """Test text truncation."""
    long_text = "A" * 600  # 600 characters
    truncated = truncate_text(long_text, max_length=500)
    assert len(truncated) == 503  # 500 + 3 for "..."
    assert truncated.endswith("...")


def test_truncate_text_short():
    """Test that short text is not truncated."""
    short_text = "Short text"
    result = truncate_text(short_text, max_length=500)
    assert result == short_text


def test_validate_environment_variables():
    """Test environment variable validation."""
    # This test assumes that the required environment variables are not set
    # in the test environment, so it should return a list of missing variables
    missing_vars = validate_environment_variables()
    required_vars = [
        "COHERE_API_KEY",
        "QDRANT_URL", 
        "QDRANT_API_KEY",
        "NEON_DATABASE_URL"
    ]
    
    # Check that all required variables are in the missing list
    for var in required_vars:
        assert var in missing_vars