from core.ai.brain.state import AIState
from .tool import Tool


class ToolManager:
    """
    Chooses which tool VOID should use.
    """

    async def choose_tool(
        self,
        state: AIState,
    ) -> AIState:

        if state.intent == "coding":

            state.selected_tool = Tool.LLM.value

        elif state.intent == "memory":

            state.selected_tool = Tool.MEMORY.value

        elif state.intent == "search":

            state.selected_tool = Tool.WEB_SEARCH.value

        else:

            state.selected_tool = Tool.LLM.value

        print("=" * 60)
        print("Selected Tool:")
        print(state.selected_tool)
        print("=" * 60)

        return state