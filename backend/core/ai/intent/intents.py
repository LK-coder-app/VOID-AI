from enum import Enum


class Intent(str, Enum):
    CHAT = "chat"

    QUESTION = "question"

    GREETING = "greeting"

    CODING = "coding"

    EXPLAIN = "explain"

    SUMMARIZE = "summarize"

    MEMORY = "memory"

    SEARCH = "search"

    UNKNOWN = "unknown"