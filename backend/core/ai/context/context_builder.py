from core.ai.brain.state import AIState


class ContextBuilder:
    """
    Builds conversational context.
    """

    async def build(self, state: AIState) -> AIState:

        return state