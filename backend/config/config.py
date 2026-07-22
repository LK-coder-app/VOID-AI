from functools import lru_cache

from dotenv import load_dotenv
from pydantic_settings import BaseSettings


# Load environment variables
load_dotenv()


class Settings(BaseSettings):
    """
    Central configuration for the VOID backend.

    Every configuration value should be accessed
    through this class.
    """

    # --------------------------------------------------
    # Application
    # --------------------------------------------------

    APP_NAME: str = "VOID"

    DEBUG: bool = True

    HOST: str = "127.0.0.1"

    PORT: int = 8000

    # --------------------------------------------------
    # LLM
    # --------------------------------------------------
    GEMINI_API_KEY: str = ""

    GEMINI_MODEL: str = "gemini-2.5-flash"

    OPENAI_API_KEY: str

    LLM_PROVIDER: str = "openai"

    LLM_MODEL: str = "gpt-5.5"

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache
def get_settings() -> Settings:
    """
    Returns a singleton Settings object.

    lru_cache ensures configuration is loaded
    only once during application lifetime.
    """
    return Settings()


settings = get_settings()