"""
Basic test to verify the application structure and imports work correctly.
"""
import sys
import os

# Add backend to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

def test_imports():
    """Test that all modules can be imported without errors."""
    try:
        from backend.config.settings import settings
        print("✓ Settings imported successfully")
        
        from backend.models.request import Query
        print("✓ Query model imported successfully")
        
        from backend.models.response import Response
        print("✓ Response model imported successfully")
        
        from backend.api.chat_router import router
        print("✓ Chat router imported successfully")
        
        from backend.services.retrieval_service import RetrievalService
        print("✓ Retrieval service imported successfully")
        
        from backend.services.llm_service import LLMService
        print("✓ LLM service imported successfully")
        
        from backend.database.qdrant_client import QdrantClientWrapper
        print("✓ Qdrant client imported successfully")
        
        from backend.database.postgres_client import PostgresClient
        print("✓ Postgres client imported successfully")
        
        print("\nAll modules imported successfully!")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = test_imports()
    if success:
        print("\n✓ Application structure verification passed!")
    else:
        print("\n✗ Application structure verification failed!")
        sys.exit(1)