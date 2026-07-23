from core.ai.brain.brain import Brain
from models.chat import ChatResponse


class ChatService:
    """
    Handles chat-related business logic.
    """

    def __init__(self):

        self.brain = Brain()

    async def chat(
        self,
        message: str,
    ) -> ChatResponse:

        response = await self.brain.think(
            message=message,
        )

        return ChatResponse(
            response=response,
        )