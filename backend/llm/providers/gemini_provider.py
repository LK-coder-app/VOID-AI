from google import genai

from config.config import settings
from llm.providers.base_provider import BaseLLMProvider


class GeminiProvider(BaseLLMProvider):
    """
    Google Gemini implementation.
    """

    def __init__(self):
        print("=" * 60)
        print("Gemini Provider Initializing")
        print("Provider:", settings.LLM_PROVIDER)
        print("Model:", settings.GEMINI_MODEL)
        print("API Key Prefix:", settings.GEMINI_API_KEY[:8])
        print("=" * 60)

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY,
        )

    async def generate_response(
        self,
        message: str,
        system_prompt: str | None = None,
    ) -> str:

        prompt = message

        if system_prompt:
            prompt = f"{system_prompt}\n\nUser: {message}"

        response = self.client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )

        return response.text