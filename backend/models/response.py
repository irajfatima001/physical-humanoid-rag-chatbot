from pydantic import BaseModel
from typing import List, Optional
from backend.models.entities import RetrievedContent
import uuid
from datetime import datetime


class Response(BaseModel):
    """
    Model representing the chatbot's response to a user's query.
    """
    response_id: str = str(uuid.uuid4())
    answer: str
    refusal_flag: bool = False
    refusal_reason: Optional[str] = None
    source_chunks: List[RetrievedContent] = []
    timestamp: datetime = datetime.now()
    query_id: str

    class Config:
        # Allow datetime serialization
        json_encoders = {
            datetime: lambda dt: dt.isoformat(),
        }