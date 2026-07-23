from dataclasses import dataclass, field

@dataclass
class AIState:

    user_message: str

    conversation_id: str | None = None

    intent: str | None = None

    emotion: str | None = None

    plan: list[str] = field(default_factory=list)

    reasoning: list[str] = field(default_factory=list)

    selected_tool: str = "llm"

    context: str = ""

    response: str = ""