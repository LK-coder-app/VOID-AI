class MemoryManager:
    """
    Handles conversation memory.
    """

    MAX_HISTORY = 20

    def __init__(self):
        self.conversations = {}

    def get_history(
        self,
        conversation_id: str,
    ):
        return self.conversations.get(
            conversation_id,
            [],
        )

    def add_message(
        self,
        conversation_id: str,
        role: str,
        content: str,
    ):

        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = []

        self.conversations[conversation_id].append(
            {
                "role": role,
                "content": content,
            }
        )

        # Keep only the latest messages

        if len(self.conversations[conversation_id]) > self.MAX_HISTORY:

            self.conversations[conversation_id] = (
                self.conversations[conversation_id][-self.MAX_HISTORY:]
            )

    def clear_history(
        self,
        conversation_id: str,
    ):

        self.conversations.pop(
            conversation_id,
            None,
        )