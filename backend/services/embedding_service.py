from typing import List, Dict, Any
from backend.config.settings import settings
from backend.config import constants as consts
from backend.utils.logger import app_logger
from backend.database.qdrant_client import QdrantClientWrapper
from backend.database.postgres_client import PostgresClient
from backend.models.entities import RetrievedContent
import cohere
import asyncio
import uuid


class EmbeddingService:
    """
    Service for handling content embedding and vector storage operations.
    """
    def __init__(self):
        try:
            self.cohere_client = cohere.Client(settings.cohere_api_key)
        except Exception as e:
            app_logger.warning(f"Failed to initialize Cohere client: {e}")
            self.cohere_client = None
        self.qdrant_client = QdrantClientWrapper()
        self.postgres_client = PostgresClient()

    async def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Create embeddings for a list of texts using Cohere.
        """
        if not self.cohere_client:
            raise Exception("Cohere client not initialized. Check API key configuration.")

        try:
            response = self.cohere_client.embed(
                texts=texts,
                model=consts.COHERE_MODEL
            )
            app_logger.debug(f"Created embeddings for {len(texts)} texts")
            return response.embeddings
        except Exception as e:
            app_logger.error(f"Failed to create embeddings: {str(e)}")
            raise

    async def store_content_chunk(self, text: str, source_document: str, page_number: int = None, metadata: Dict[str, Any] = None):
        """
        Store a content chunk in both PostgreSQL and Qdrant.
        """
        if metadata is None:
            metadata = {}
        
        # Create embedding for the text
        embeddings = await self.create_embeddings([text])
        vector = embeddings[0]  # Get the first (and only) embedding
        
        # Generate a unique content ID
        content_id = str(uuid.uuid4())
        
        # Prepare payload for Qdrant
        payload = {
            "text": text,
            "source_document": source_document,
            "page_number": page_number,
            "metadata": metadata
        }
        
        # Store in PostgreSQL
        await self.postgres_client.save_content_chunk(
            content_id=content_id,
            text=text,
            source_document=source_document,
            metadata=metadata
        )
        
        # Store in Qdrant
        await self.qdrant_client.upsert_vectors(
            content_id=content_id,
            vector=vector,
            payload=payload
        )
        
        app_logger.info(f"Stored content chunk with ID: {content_id}")
        return content_id

    async def search_similar_content(self, query_text: str, limit: int = consts.SEARCH_LIMIT) -> List[RetrievedContent]:
        """
        Search for content similar to the query text.
        """
        try:
            # Create embedding for the query
            embeddings = await self.create_embeddings([query_text])
            query_vector = embeddings[0]
            
            # Search in Qdrant
            results = await self.qdrant_client.search_vectors(
                query_vector=query_vector,
                limit=limit
            )
            
            # Convert results to RetrievedContent objects
            retrieved_content = []
            for result in results:
                retrieved_content.append(
                    RetrievedContent(
                        content_id=result["content_id"],
                        text=result["text"],
                        source_document=result["source_document"],
                        page_number=result["page_number"],
                        similarity_score=result["similarity_score"],
                        metadata=result["metadata"]
                    )
                )
            
            app_logger.debug(f"Retrieved {len(retrieved_content)} similar content chunks")
            return retrieved_content
        except Exception as e:
            app_logger.error(f"Failed to search similar content: {str(e)}")
            raise

    async def chunk_and_store_document(self, document_text: str, source_document: str, chunk_size: int = 500):
        """
        Split a document into chunks and store each chunk.
        """
        # Split the document into chunks
        chunks = []
        for i in range(0, len(document_text), chunk_size):
            chunk_text = document_text[i:i + chunk_size]
            chunks.append(chunk_text)
        
        content_ids = []
        for chunk_text in chunks:
            content_id = await self.store_content_chunk(
                text=chunk_text,
                source_document=source_document,
                page_number=(len(content_ids) // chunk_size) + 1
            )
            content_ids.append(content_id)
        
        app_logger.info(f"Chunked and stored document '{source_document}' into {len(content_ids)} chunks")
        return content_ids