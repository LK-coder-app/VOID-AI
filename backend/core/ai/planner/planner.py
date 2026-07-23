from core.ai.brain.state import AIState


class Planner:
    """
    Creates an execution plan based on user intent.
    """

    async def plan(
        self,
        state: AIState,
    ) -> AIState:

        if state.intent == "greeting":

            state.plan = [
                "Respond politely"
            ]

        elif state.intent == "coding":

            state.plan = [
                "Understand the problem",
                "Reason about the code",
                "Generate solution",
            ]

        elif state.intent == "summarize":

            state.plan = [
                "Read the content",
                "Extract key points",
                "Write summary",
            ]

        elif state.intent == "question":

            state.plan = [
                "Understand the question",
                "Find accurate information",
                "Answer clearly",
            ]

        elif state.intent == "memory":

            state.plan = [
                "Access conversation memory",
                "Retrieve relevant information",
                "Answer using memory",
            ]

        else:

            state.plan = [
                "Answer normally"
            ]

        return state