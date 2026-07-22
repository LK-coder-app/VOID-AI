from llm.manager import LLMManager
from models.chat import ChatResponse


class ChatService:
    """
    Handles chat-related business logic.
    """

    def __init__(self):

        self.llm = LLMManager()

    async def chat(
        self,
        message: str,
    ) -> ChatResponse:

        response = await self.llm.generate_response(
            message=message,
            system_prompt="You are VOID, a professional AI assistant.",
        )

        return ChatResponse(
            response=response,
        )