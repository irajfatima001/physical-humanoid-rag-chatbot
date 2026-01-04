from typing import List
from backend.config.settings import settings
from backend.config import constants as consts
from backend.utils.logger import app_logger
from backend.models.entities import RetrievedContent
import cohere
from backend.utils.helpers import truncate_text


class LLMService:
    """
    Service for interacting with the Cohere LLM to generate responses.
    """
    def __init__(self):
        try:
            self.cohere_client = cohere.Client(settings.cohere_api_key)
        except Exception as e:
            app_logger.warning(f"Failed to initialize Cohere client: {e}")
            self.cohere_client = None

    async def generate_response(self, query_text: str, retrieved_content: List[RetrievedContent]) -> str:
        """
        Generate a response based on the query and retrieved content.
        """
        if not self.cohere_client:
            raise Exception("Cohere client not initialized. Check API key configuration.")

        try:
            # Format the context from retrieved content
            context = self._format_context(retrieved_content)

            # Create the prompt for the LLM
            prompt = self._create_prompt(query_text, context)

            # Generate the response using Cohere
            response = self.cohere_client.generate(
                model=consts.COHERE_MODEL,
                prompt=prompt,
                max_tokens=consts.MAX_TOKENS,
                temperature=consts.TEMPERATURE
            )

            # Extract the generated text
            generated_text = response.generations[0].text.strip()

            app_logger.debug(f"Generated response for query: {query_text[:50]}...")
            return generated_text
        except Exception as e:
            app_logger.error(f"Failed to generate response: {str(e)}")
            raise

    def _format_context(self, retrieved_content: List[RetrievedContent]) -> str:
        """
        Format the retrieved content into a context string for the LLM.
        """
        if not retrieved_content:
            return ""
        
        context_parts = ["Here is the relevant information from the book:"]
        for i, content in enumerate(retrieved_content, 1):
            truncated_text = truncate_text(content.text, 1000)  # Limit text length
            context_parts.append(f"{i}. {truncated_text}")
        
        return "\n\n".join(context_parts)

    def _create_prompt(self, query_text: str, context: str) -> str:
        """
        Create a prompt for the LLM based on the query and context.
        """
        if context:
            prompt = f"""
            {context}

            Based on the information above, please answer the following question:
            {query_text}

            Please provide a clear and concise answer based only on the information provided.
            If the information is not available in the provided context, please state that clearly.
            """
        else:
            prompt = f"""
            The user has asked the following question:
            {query_text}

            However, no relevant information was found in the book content to answer this question.
            Please politely inform the user that the requested information is not available in the book.
            """

        return prompt.strip()

    async def check_for_hallucinations(self, response: str, retrieved_content: List[RetrievedContent]) -> bool:
        """
        Check if the response contains hallucinations by comparing it with the retrieved content.
        This is a simplified check - in a production system, you'd want more sophisticated validation.
        """
        if not retrieved_content:
            # If no content was retrieved but a response was generated, it might be a hallucination
            return bool(response.strip())

        # For now, we'll just return False (no hallucination detected)
        # In a real implementation, you'd have more sophisticated checks
        return False

    async def prevent_hallucinations(self, query_text: str, response: str, retrieved_content: List[RetrievedContent]) -> str:
        """
        Apply hallucination prevention techniques to the response.
        This method would implement techniques to ensure the response is grounded in the retrieved content.
        """
        # In a real implementation, you would:
        # 1. Cross-check facts in the response with the retrieved content
        # 2. Ensure the response doesn't introduce new information not present in the context
        # 3. Verify that any claims made are supported by the retrieved content

        # For now, we'll just return the response as is
        # In a real implementation, you might modify the response to ensure it's grounded
        return response