from fastapi import APIRouter

from models.chat import ChatRequest, ChatResponse
from services.chat_service import ChatService

router = APIRouter(
    prefix="/api/v1",
    tags=["Chat"],
)

chat_service = ChatService()


@router.post(
    "/chat",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
) -> ChatResponse:
    """
    Main chat endpoint.
    """

    return await chat_service.chat(
        message=request.message,
    )