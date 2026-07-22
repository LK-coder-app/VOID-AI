from abc import ABC, abstractmethod


class BaseLLMProvider(ABC):
    """
    Base interface for every AI provider used by VOID.

    Any future provider (OpenAI, Claude, Gemini,
    Ollama, Qwen, etc.) must inherit from this class.

    This guarantees that every provider exposes
    the same public methods.
    """

    @abstractmethod
    async def generate_response(
        self,
        message: str,
        system_prompt: str | None = None,
    ) -> str:
        """
        Generate a response from the language model.

        Args:
            message:
                User message.

            system_prompt:
                Optional system instruction.

        Returns:
            Generated text response.
        """
        pass