from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from azure.identity.aio import AzureCliCredential

from src.config.settings import settings


def create_agent(credential, name: str, instructions: str):

    if not settings.AI_ENABLED:
        raise RuntimeError("AI integration is disabled")

    if not settings.FOUNDRY_PROJECT_ENDPOINT:
        raise ValueError("Foundry endpoint is missing")

    if not settings.FOUNDRY_MODEL:
        raise ValueError("Model deployment is missing")

    client = FoundryChatClient(
        project_endpoint=settings.FOUNDRY_PROJECT_ENDPOINT,
        model=settings.FOUNDRY_MODEL,
        credential=credential
    )

    return Agent(
        client=client,
        name=name,
        instructions=instructions
    )