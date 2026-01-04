import asyncio
import psycopg2
from psycopg2.extras import RealDictCursor
from backend.config.settings import settings
from backend.utils.logger import app_logger
from typing import Optional


class PostgresClient:
    """
    Client for interacting with the Neon PostgreSQL database.
    """
    def __init__(self):
        self.connection = None

    async def connect(self):
        """
        Establish a connection to the PostgreSQL database.
        """
        try:
            # Create a connection using psycopg2
            self.connection = psycopg2.connect(
                settings.neon_database_url,
                cursor_factory=RealDictCursor
            )
            app_logger.info("Successfully connected to PostgreSQL database")
        except Exception as e:
            app_logger.error(f"Failed to connect to PostgreSQL database: {str(e)}")
            raise

    async def disconnect(self):
        """
        Close the connection to the PostgreSQL database.
        """
        if self.connection:
            self.connection.close()
            app_logger.info("Disconnected from PostgreSQL database")

    def execute_query(self, query: str, *args):
        """
        Execute a query against the database.
        """
        if not self.connection:
            raise Exception("Database connection not established")

        with self.connection.cursor() as cursor:
            cursor.execute(query, args)
            return cursor.fetchall()

    def execute_command(self, command: str, *args):
        """
        Execute a command (INSERT, UPDATE, DELETE) against the database.
        """
        if not self.connection:
            raise Exception("Database connection not established")

        with self.connection.cursor() as cursor:
            cursor.execute(command, args)
            self.connection.commit()
            return cursor.rowcount

    def get_content_chunks(self, limit: int = 100):
        """
        Retrieve content chunks from the database.
        """
        query = "SELECT * FROM content_chunks LIMIT %s"
        return self.execute_query(query, limit)

    def save_content_chunk(self, content_id: str, text: str, source_document: str, metadata: dict):
        """
        Save a content chunk to the database.
        """
        command = """
        INSERT INTO content_chunks (content_id, text, source_document, metadata)
        VALUES (%s, %s, %s, %s)
        """
        return self.execute_command(command, content_id, text, source_document, metadata)