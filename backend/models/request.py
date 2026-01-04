from pydantic import BaseModel, validator
from typing import Optional
from backend.config import constants as consts


class Query(BaseModel):
    """
    Model representing a user's question about the book content.
    """
    query_text: str
    selected_text: Optional[str] = None
    user_id: Optional[str] = None

    @validator('query_text')
    def validate_query_text(cls, v):
        if not v or not v.strip():
            raise ValueError(consts.ERROR_EMPTY_QUERY)
        if len(v.strip()) < consts.MIN_QUERY_LENGTH:
            raise ValueError(consts.ERROR_SHORT_QUERY)
        if len(v) > consts.MAX_QUERY_LENGTH:
            raise ValueError(consts.ERROR_LONG_QUERY)
        return v.strip()

    @validator('selected_text')
    def validate_selected_text(cls, v):
        if v is not None:
            if len(v.strip()) < consts.MIN_SELECTED_TEXT_LENGTH:
                raise ValueError(consts.ERROR_SHORT_SELECTED_TEXT)
        return v