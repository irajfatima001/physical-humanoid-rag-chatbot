from qdrant_client import QdrantClient
from qdrant_client.http import models
from backend.config.settings import settings
from backend.config import constants as consts
from backend.utils.logger import app_logger
from typing import List, Dict, Any, Optional
import uuid


class QdrantClientWrapper:
    """
    Wrapper for the Qdrant client to handle vector storage operations.
    """
    def __init__(self):
        self.client = QdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key,
            prefer_grpc=False  # Using HTTP for better compatibility
        )
        self.collection_name = "book_content"

    async def create_collection(self):
        """
        Create the collection for storing book content vectors if it doesn't exist.
        """
        try:
            # Check if collection exists
            collections = await self.client.get_collections()
            collection_exists = any(col.name == self.collection_name for col in collections.collections)
            
            if not collection_exists:
                # Create the collection
                await self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(
                        size=consts.VECTOR_DIMENSION,
                        distance=models.Distance.COSINE
                    )
                )
                app_logger.info(f"Created Qdrant collection: {self.collection_name}")
            else:
                app_logger.info(f"Qdrant collection {self.collection_name} already exists")
        except Exception as e:
            app_logger.error(f"Failed to create Qdrant collection: {str(e)}")
            raise

    async def upsert_vectors(self, content_id: str, vector: List[float], payload: Dict[str, Any]):
        """
        Upsert a vector with its payload into the collection.
        """
        try:
            await self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=content_id,
                        vector=vector,
                        payload=payload
                    )
                ]
            )
            app_logger.debug(f"Upserted vector for content_id: {content_id}")
        except Exception as e:
            app_logger.error(f"Failed to upsert vector for content_id {content_id}: {str(e)}")
            raise

    async def search_vectors(self, query_vector: List[float], limit: int = consts.SEARCH_LIMIT) -> List[Dict[str, Any]]:
        """
        Search for similar vectors in the collection.
        """
        try:
            results = await self.client.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                limit=limit
            )

            # Format results to match our RetrievedContent model
            formatted_results = []
            for result in results:
                formatted_results.append({
                    "content_id": result.id,
                    "text": result.payload.get("text", ""),
                    "source_document": result.payload.get("source_document", ""),
                    "page_number": result.payload.get("page_number"),
                    "similarity_score": result.score,
                    "metadata": result.payload.get("metadata", {})
                })

            app_logger.debug(f"Found {len(formatted_results)} similar vectors")
            return formatted_results
        except Exception as e:
            app_logger.error(f"Failed to search vectors: {str(e)}")
            # Return empty list as fallback when vector database is unavailable
            return []

    async def delete_vectors(self, content_ids: List[str]):
        """
        Delete vectors by their IDs.
        """
        try:
            await self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.PointIdsList(
                    points=content_ids
                )
            )
            app_logger.debug(f"Deleted vectors for content_ids: {content_ids}")
        except Exception as e:
            app_logger.error(f"Failed to delete vectors: {str(e)}")
            raise

    async def get_vector_count(self) -> int:
        """
        Get the total count of vectors in the collection.
        """
        try:
            collection_info = await self.client.get_collection(self.collection_name)
            return collection_info.points_count
        except Exception as e:
            app_logger.error(f"Failed to get vector count: {str(e)}")
            raise