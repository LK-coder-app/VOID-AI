from .intents import Intent


class IntentDetector:
    """
    Detects the user's intent.
    """

    def detect(self, message: str) -> Intent:

        text = message.lower()
        words = text.split()

        if any(word in words for word in [
            "hi",
            "hello",
            "hey",
        ]):
            return Intent.GREETING

        if any(word in text for word in [
            "remember",
            "forget",
            "my name",
        ]):
            return Intent.MEMORY

        if any(word in text for word in [
            "summarize",
            "summary",
        ]):
            return Intent.SUMMARIZE

        if any(word in text for word in [
            "code",
            "python",
            "flutter",
            "java",
            "bug",
            "error",
        ]):
            return Intent.CODING

        if any(word in words for word in [
            "what",
            "why",
            "how",
            "where",
            "when",
        ]):
            return Intent.QUESTION

        return Intent.CHAT