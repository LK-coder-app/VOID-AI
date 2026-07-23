from core.ai.brain.state import AIState


class Reasoner:
    """
    Performs reasoning before asking the LLM.
    """

    async def reason(
        self,
        state: AIState,
    ) -> AIState:

        thoughts = []

        if state.intent == "coding":
            thoughts.append(
                "Think like an experienced software engineer."
            )

            thoughts.append(
                "Check for possible bugs."
            )

            thoughts.append(
                "Prefer optimized solutions."
            )

        elif state.intent == "question":

            thoughts.append(
                "Find the most accurate answer."
            )

        elif state.intent == "summarize":

            thoughts.append(
                "Keep only the important information."
            )

        else:

            thoughts.append(
                "Answer naturally."
            )

        state.reasoning = thoughts

        print("=" * 60)
        print("Reasoning:")
        print(thoughts)
        print("=" * 60)

        return state