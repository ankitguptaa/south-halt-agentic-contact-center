import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = os.getenv(
        "APP_NAME",
        "South Halt Agentic Contact Center"
    )

    APP_ENV = os.getenv("APP_ENV", "development")

    FOUNDRY_PROJECT_ENDPOINT = os.getenv(
        "FOUNDRY_PROJECT_ENDPOINT", ""
    )

    FOUNDRY_MODEL = os.getenv(
        "FOUNDRY_MODEL", "gpt-4.1-mini"
    )

    AI_ENABLED = (
        os.getenv("AI_ENABLED", "false").lower() == "true"
    )

    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()