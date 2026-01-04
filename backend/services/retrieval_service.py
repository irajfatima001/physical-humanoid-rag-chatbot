from typing import List, Optional
from backend.config.settings import settings
from backend.config import constants as consts
from backend.utils.logger import app_logger
from backend.models.entities import RetrievedContent
from backend.services.embedding_service import EmbeddingService


class RetrievalService:
    """
    Service for handling content retrieval in both RAG and selected-text modes.
    """
    def __init__(self):
        self.embedding_service = EmbeddingService()

    async def retrieve_content(self, query_text: str, selected_text: Optional[str] = None) -> List[RetrievedContent]:
        """
        Retrieve content based on the query, using either selected text or RAG mode.
        This method also tracks which content chunks were used for source awareness.
        """
        if selected_text:
            # Selected-text mode: return the selected text as the only content
            app_logger.info("Using selected-text mode for retrieval")
            retrieved_chunks = await self._retrieve_from_selected_text(query_text, selected_text)
        else:
            # Normal RAG mode: retrieve from book content
            app_logger.info("Using normal RAG mode for retrieval")
            retrieved_chunks = await self._retrieve_from_book_content(query_text)

        # Track the content chunks used for this query (source awareness)
        await self._track_content_usage(query_text, retrieved_chunks)

        return retrieved_chunks

    async def _track_content_usage(self, query_text: str, retrieved_chunks: List[RetrievedContent]):
        """
        Track which content chunks were used to answer a query for source awareness.
        In a real implementation, this would store the usage in a database or log.
        """
        chunk_ids = [chunk.content_id for chunk in retrieved_chunks]
        app_logger.info(f"Tracked content usage: query '{query_text[:30]}...' used chunks {chunk_ids}")

    async def _retrieve_from_selected_text(self, query_text: str, selected_text: str) -> List[RetrievedContent]:
        """
        Retrieve content when selected text is provided.
        In this mode, we return the selected text as the only content chunk.
        This ensures that vector search is completely bypassed.
        """
        # Create a RetrievedContent object with the selected text
        retrieved_content = RetrievedContent(
            text=selected_text,
            source_document="selected_text",
            similarity_score=1.0,  # Perfect match since it's the selected text
            metadata={"source": "user_selected"}
        )

        app_logger.debug("Retrieved content from selected text, bypassing vector search")
        return [retrieved_content]

    async def _retrieve_from_book_content(self, query_text: str) -> List[RetrievedContent]:
        """
        Retrieve content from the book using vector search.
        This implements the normal RAG mode.
        """
        try:
            # Use the embedding service to search for similar content
            retrieved_content = await self.embedding_service.search_similar_content(query_text)

            app_logger.debug(f"Retrieved {len(retrieved_content)} content chunks from book using RAG mode")
            return retrieved_content
        except Exception as e:
            app_logger.error(f"Failed to retrieve content from book in RAG mode: {str(e)}")
            # Return an empty list if retrieval fails
            return []

    async def is_content_relevant(self, query_text: str, content_chunks: List[RetrievedContent], threshold: float = 0.3) -> bool:
        """
        Check if any of the content chunks are relevant to the query.
        """
        if not content_chunks:
            return False
        
        # Check if any chunk has a similarity score above the threshold
        relevant_chunks = [chunk for chunk in content_chunks if chunk.similarity_score >= threshold]
        
        return len(relevant_chunks) > 0