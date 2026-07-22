from openai import AsyncOpenAI

from config.config import settings
from llm.providers.base_provider import BaseLLMProvider


class OpenAIProvider(BaseLLMProvider):
    """
    OpenAI implementation of the BaseLLMProvider interface.
    """

    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=settings.OPENAI_API_KEY
        )

    async def generate_response(
        self,
        message: str,
        system_prompt: str | None = None,
    ) -> str:

        input_messages = []

        if system_prompt:
            input_messages.append(
                {
                    "role": "system",
                    "content": system_prompt,
                }
            )

        input_messages.append(
            {
                "role": "user",
                "content": message,
            }
        )

        response = await self.client.responses.create(
            model=settings.LLM_MODEL,
            input=input_messages,
        )

        return response.output_text