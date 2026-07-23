from enum import Enum


class Tool(str, Enum):
    LLM = "llm"

    CALCULATOR = "calculator"

    WEB_SEARCH = "web_search"

    MEMORY = "memory"

    DOCUMENT = "document"

    NONE = "none"