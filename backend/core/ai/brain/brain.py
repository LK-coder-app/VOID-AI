from llm.manager import LLMManager
from core.ai.prompts.system_prompt import SystemPromptBuilder
from core.ai.memory.memory_manager import MemoryManager
from core.ai.intent.detector import IntentDetector
from core.ai.emotion.detector import EmotionDetector
from core.ai.planner.planner import Planner
from core.ai.reasoner.reasoner import Reasoner
from core.ai.tools.manager import ToolManager

from .pipeline import BrainPipeline
from .state import AIState


class Brain:
    """
    Central intelligence of VOID.

    Every user request passes through here.
    """

    def __init__(self):
        self.pipeline = BrainPipeline()
        self.prompt_builder = SystemPromptBuilder()
        self.memory = MemoryManager()
        self.llm = LLMManager()
        self.intent_detector = IntentDetector()
        self.emotion_detector = EmotionDetector()
        self.planner = Planner()
        self.reasoner = Reasoner()
        self.tool_manager = ToolManager()

    async def think(
        self,
        message: str,
        conversation_id: str | None = None,
    ) -> str:

        if conversation_id is None:
            conversation_id = "default"

        intent = self.intent_detector.detect(message)
        emotion = self.emotion_detector.detect(message)

        print("Emotion Detected:", emotion)
        print("=" * 60)
        print("Intent Detected:", intent)
        print("=" * 60)

        state = AIState(
            user_message=message,
            conversation_id=conversation_id,
            intent=intent.value,
            emotion=emotion.value,
        )

        state = await self.planner.plan(state)
        state = await self.reasoner.reason(state)
        state = await self.tool_manager.choose_tool(state)

        print("=" * 60)
        print("Current AI State")
        print("- Intent:", state.intent)
        print("- Emotion:", state.emotion)
        print("- Tool:", state.selected_tool)
        print("- Plan:", state.plan)
        print("- Reasoning:", state.reasoning)
        print("=" * 60)

        print("=" * 60)
        print("Execution Plan:")
        print(state.plan)
        print("=" * 60)

        # Save user message
        self.memory.add_message(
            conversation_id,
            "user",
            message,
        )

        history = self.memory.get_history(conversation_id)

        history_text = ""

        for msg in history:
            history_text += f"{msg['role']}: {msg['content']}\n"

        system_prompt = self.prompt_builder.build(
            conversation_history=history_text,
            intent=state.intent,
            emotion=state.emotion,
            plan=state.plan,
            reasoning=state.reasoning,
        )

        response = await self.llm.generate_response(
            message=message,
            system_prompt=system_prompt,
        )

        # Save assistant response
        self.memory.add_message(
            conversation_id,
            "assistant",
            response,
        )

        return response