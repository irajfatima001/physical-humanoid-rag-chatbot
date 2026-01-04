from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid


class RetrievedContent(BaseModel):
    """
    Model representing chunks of book content retrieved based on vector similarity to the user's query.
    """
    content_id: str = str(uuid.uuid4())
    text: str
    source_document: str
    page_number: Optional[int] = None
    similarity_score: float  # Between 0 and 1
    metadata: Dict[str, Any] = {}


class QueryEntity(BaseModel):
    """
    Entity representing a user's question about the book content.
    """
    query_id: str = str(uuid.uuid4())
    query_text: str
    selected_text: Optional[str] = None
    user_id: Optional[str] = None
    timestamp: datetime = datetime.now()
    status: str = "PENDING"  # PENDING, PROCESSING, COMPLETED, FAILED


class ResponseEntity(BaseModel):
    """
    Entity representing the chatbot's response to the user's query.
    """
    response_id: str = str(uuid.uuid4())
    answer: str
    refusal_flag: bool = False
    refusal_reason: Optional[str] = None
    source_chunks: List[RetrievedContent] = []
    timestamp: datetime = datetime.now()
    query_id: str
    status: str = "GENERATED"  # GENERATED, DELIVERED, FLAGGED