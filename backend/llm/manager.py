from config.config import settings
from llm.provider_registry import ProviderRegistry
from llm.providers.base_provider import BaseLLMProvider


class LLMManager:
    """
    Central manager responsible for communicating
    with the configured LLM provider.
    """

    def __init__(self):
        self.registry = ProviderRegistry()

    @property
    def provider(self) -> BaseLLMProvider:
        return self.registry.get(settings.LLM_PROVIDER)

    async def generate_response(
        self,
        message: str,
        system_prompt: str | None = None,
    ) -> str:
        return await self.provider.generate_response(
            message=message,
            system_prompt=system_prompt,
        )