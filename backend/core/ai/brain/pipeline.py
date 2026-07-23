from .state import AIState

from core.ai.context.context_builder import ContextBuilder
from core.ai.reasoner.reasoner import Reasoner
from core.ai.planner.planner import Planner


class BrainPipeline:
    """
    Executes the AI processing pipeline.
    """

    def __init__(self):
        self.context_builder = ContextBuilder()
        self.reasoner = Reasoner()
        self.planner = Planner()

    async def run(self, state: AIState) -> AIState:

        state = await self.context_builder.build(state)

        state = await self.reasoner.reason(state)

        state = await self.planner.plan(state)

        return state