import re
from typing import List
from backend.models.entities import RetrievedContent


def sanitize_input(text: str) -> str:
    """
    Sanitize user input by removing potentially harmful characters/sequences.
    
    Args:
        text: Input text to sanitize
        
    Returns:
        Sanitized text
    """
    if not text:
        return text
    
    # Remove potentially dangerous patterns
    # This is a basic implementation - in production, consider using a more robust library
    sanitized = re.sub(r'<script[^>]*>.*?</script>', '', text, flags=re.IGNORECASE | re.DOTALL)
    sanitized = re.sub(r'javascript:', '', sanitized, flags=re.IGNORECASE)
    sanitized = re.sub(r'vbscript:', '', sanitized, flags=re.IGNORECASE)
    
    return sanitized.strip()


def calculate_similarity_score(text1: str, text2: str) -> float:
    """
    Calculate a basic similarity score between two texts.
    This is a placeholder implementation - in a real system, you'd use vector embeddings.
    
    Args:
        text1: First text
        text2: Second text
        
    Returns:
        Similarity score between 0 and 1
    """
    if not text1 or not text2:
        return 0.0
    
    # Simple word overlap as a placeholder
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    
    if not words1 and not words2:
        return 1.0
    if not words1 or not words2:
        return 0.0
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    return len(intersection) / len(union)


def filter_relevant_chunks(chunks: List[RetrievedContent], threshold: float = 0.1) -> List[RetrievedContent]:
    """
    Filter retrieved content chunks based on their similarity score.
    
    Args:
        chunks: List of retrieved content chunks
        threshold: Minimum similarity score threshold
        
    Returns:
        Filtered list of content chunks
    """
    return [chunk for chunk in chunks if chunk.similarity_score >= threshold]


def truncate_text(text: str, max_length: int = 500) -> str:
    """
    Truncate text to a maximum length, adding ellipsis if truncated.
    
    Args:
        text: Text to truncate
        max_length: Maximum length of the text
        
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."


def validate_environment_variables() -> List[str]:
    """
    Validate that required environment variables are set.
    
    Returns:
        List of missing environment variables
    """
    import os
    
    required_vars = [
        "COHERE_API_KEY",
        "QDRANT_URL", 
        "QDRANT_API_KEY",
        "NEON_DATABASE_URL"
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    return missing_vars