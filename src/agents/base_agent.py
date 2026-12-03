import logging
import asyncio

from azure.identity.aio import AzureCliCredential

from src.services.foundry_client import create_agent
from src.config.settings import settings

logger = logging.getLogger(__name__)


class BaseAgent:

    name = "BaseAgent"
    instructions = ""

    async def run(self, message: str) -> str:

        if not settings.AI_ENABLED:
            return "AI assistance is currently disabled."

        try:
            async with AzureCliCredential() as credential:

                agent = create_agent(
                    credential=credential,
                    name=self.name,
                    instructions=self.instructions
                )

                result = await asyncio.wait_for(
                    agent.run(message),
                    timeout=60
                )

                return result.text.strip()

        except Exception as exc:

            logger.warning(
                "Agent %s failed: %s",
                self.name,
                type(exc).__name__
            )

            return (
                "The AI service is temporarily unavailable. "
                "Please contact a human representative."
            )