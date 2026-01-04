import sys
import os

# Add the project root directory to the Python path so imports work correctly
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Also add the backend directory to the path for relative imports within the backend package
backend_dir = os.path.dirname(os.path.abspath(__file__))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.chat_router import router as chat_router
from utils.logger import app_logger
import uvicorn


# Create FastAPI application instance
app = FastAPI(
    title="RAG Book Chatbot API",
    description="API for the RAG Book Chatbot that allows users to ask questions about book content",
    version="1.0.0"
)

# Add CORS middleware to allow communication with the Docusaurus frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the chat router
app.include_router(chat_router)

# Add basic root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the RAG Book Chatbot API"}

# Add startup event to log application start
@app.on_event("startup")
def startup_event():
    app_logger.info("RAG Book Chatbot API starting up")

# Add shutdown event to log application shutdown
@app.on_event("shutdown")
def shutdown_event():
    app_logger.info("RAG Book Chatbot API shutting down")


if __name__ == "__main__":
    # This allows running the app directly with Python for development
    uvicorn.run(app, host="0.0.0.0", port=8000)