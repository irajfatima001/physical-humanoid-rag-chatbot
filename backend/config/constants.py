# Application constants

# API Response constants
DEFAULT_TIMEOUT = 30  # seconds
MAX_QUERY_LENGTH = 1000  # characters
MIN_QUERY_LENGTH = 10  # characters
MIN_SELECTED_TEXT_LENGTH = 10  # characters

# Database constants
MAX_CONTENT_CHUNKS = 10000  # maximum number of content chunks to handle

# Cohere constants
COHERE_MODEL = "command-r-plus"
MAX_TOKENS = 1000
TEMPERATURE = 0.3

# Qdrant constants
VECTOR_DIMENSION = 1024  # dimension of the embeddings
SEARCH_LIMIT = 10  # number of results to return from vector search

# Error messages
ERROR_EMPTY_QUERY = "Query text is required and cannot be empty"
ERROR_SHORT_QUERY = f"Query text must be at least {MIN_QUERY_LENGTH} characters long"
ERROR_LONG_QUERY = f"Query text must be no more than {MAX_QUERY_LENGTH} characters long"
ERROR_SHORT_SELECTED_TEXT = f"Selected text must be at least {MIN_SELECTED_TEXT_LENGTH} characters long"
ERROR_NO_RELEVANT_CONTENT = "The requested information is not available in the book content."
ERROR_INVALID_REQUEST = "Invalid request parameters"
ERROR_INTERNAL_ERROR = "An internal error occurred while processing the request"
ERROR_VECTOR_DB_UNAVAILABLE = "The vector database is temporarily unavailable"

# Status messages
STATUS_HEALTHY = "healthy"
STATUS_UNHEALTHY = "unhealthy"