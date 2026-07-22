from llm.providers.openai_provider import OpenAIProvider
from llm.providers.gemini_provider import GeminiProvider


class ProviderRegistry:

    def __init__(self):

        self.providers = {
            "openai": OpenAIProvider(),
            "gemini": GeminiProvider(),
        }

    def register(self, name, provider):
        self.providers[name] = provider

    def get(self, name):

        if name not in self.providers:
            raise ValueError(
                f"Provider '{name}' is not registered."
            )

        return self.providers[name]