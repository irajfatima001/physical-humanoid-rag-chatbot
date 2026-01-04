from pydantic import BaseModel
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

class Settings(BaseModel):
    """
    Application settings loaded from environment variables.
    """
    cohere_api_key: str = os.getenv("COHERE_API_KEY", "")
    qdrant_url: str = os.getenv("QDRANT_URL", "")
    qdrant_api_key: str = os.getenv("QDRANT_API_KEY", "")
    neon_database_url: str = os.getenv("NEON_DATABASE_URL", "")
    debug_mode: bool = os.getenv("DEBUG_MODE", "false").lower() == "true"

    class Config:
        # This allows the use of environment variables
        env_file = ".env"

    @classmethod
    def validate_settings(cls):
        """
        Validate that all required environment variables are set.
        Raises ValueError if any required variable is missing or empty.
        """
        settings = cls()

        required_vars = [
            ("COHERE_API_KEY", settings.cohere_api_key),
            ("QDRANT_URL", settings.qdrant_url),
            ("QDRANT_API_KEY", settings.qdrant_api_key),
            ("NEON_DATABASE_URL", settings.neon_database_url),
        ]

        missing_vars = [var_name for var_name, var_value in required_vars if not var_value.strip()]

        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")

        return settings

# Create a global instance of settings
try:
    settings = Settings.validate_settings()
except ValueError as e:
    # For development/testing purposes, we'll log the error but not crash
    # In production, this would be a fatal error
    import sys
    print(f"Warning: {e}", file=sys.stderr)
    print("Note: This is acceptable for testing, but all environment variables must be set for production.", file=sys.stderr)
    # Create a settings instance with empty values for testing
    settings = Settings()