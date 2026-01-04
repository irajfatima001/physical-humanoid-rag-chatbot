from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Optional, Dict, Any
from backend.models.request import Query as QueryModel
from backend.models.response import Response
import uuid
from datetime import datetime
from backend.utils.logger import app_logger
from backend.config import constants as consts
from backend.services.retrieval_service import RetrievalService
from backend.services.llm_service import LLMService
from backend.utils.helpers import filter_relevant_chunks, sanitize_input


# Define the request schema that matches the required format
class ChatRequest(BaseModel):
    query: Dict[str, Any]  # Dictionary containing query_text and optional context


router = APIRouter()

# Initialize services
retrieval_service = RetrievalService()
llm_service = LLMService()


@router.post("/chat", response_model=Response)
async def chat_endpoint(request: ChatRequest):
    """
    Process a user query about book content and return an appropriate response.
    The request should follow this schema:
    {
      "query": {
        "query_text": string,
        "context": optional object
      }
    }
    """
    try:
        # Extract query_text and context from the request
        query_data = request.query
        query_text = query_data.get("query_text", "")
        context = query_data.get("context", {})

        # Extract selected_text from context if provided
        selected_text = context.get("selected_text") if context else None

        # Validate that query_text is provided
        if not query_text or not query_text.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="query_text is required"
            )

        # Sanitize inputs
        sanitized_query_text = sanitize_input(query_text)
        sanitized_selected_text = sanitize_input(selected_text) if selected_text else None

        # Log the incoming query
        app_logger.info(f"Processing query: {sanitized_query_text[:50]}...")

        # Generate a query ID if not provided
        query_id = str(uuid.uuid4())

        # Retrieve relevant content based on the query
        retrieved_content = await retrieval_service.retrieve_content(
            query_text=sanitized_query_text,
            selected_text=sanitized_selected_text
        )

        # Filter relevant chunks based on similarity score
        relevant_chunks = filter_relevant_chunks(retrieved_content)

        # Generate response using LLM
        answer = await llm_service.generate_response(
            query_text=sanitized_query_text,
            retrieved_content=relevant_chunks
        )

        # Check if the response is a refusal (no relevant content found)
        refusal_flag = len(relevant_chunks) == 0
        refusal_reason = consts.ERROR_NO_RELEVANT_CONTENT if refusal_flag else None

        # Create and return the response
        response = Response(
            answer=answer,
            refusal_flag=refusal_flag,
            refusal_reason=refusal_reason,
            source_chunks=relevant_chunks,
            query_id=query_id
        )

        # Log successful response
        app_logger.info(f"Successfully processed query {query_id}")

        return response
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        app_logger.error(f"Error processing query: {str(e)}")
        # Return a user-friendly error response instead of raw 500 errors
        return Response(
            answer="Sorry, I encountered an error while processing your request. Please try again.",
            refusal_flag=True,
            refusal_reason="Internal processing error",
            source_chunks=[],
            query_id=str(uuid.uuid4())
        )


@router.get("/health")
async def health_check():
    """
    Health check endpoint that returns the status of the service.
    """
    try:
        # In a real implementation, you might check database connections,
        # external service availability, etc.
        health_status = {
            "status": consts.STATUS_HEALTHY,
            "timestamp": datetime.now().isoformat(),
            "details": {
                "database": "connected",  # Placeholder
                "vector_store": "available"  # Placeholder
            }
        }
        return health_status
    except Exception as e:
        app_logger.error(f"Health check failed: {str(e)}")
        return {
            "status": consts.STATUS_UNHEALTHY,
            "timestamp": datetime.now().isoformat(),
            "details": {
                "error": str(e)
            }
        }