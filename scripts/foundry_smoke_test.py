import asyncio

from azure.identity.aio import AzureCliCredential
from src.services.foundry_client import create_agent


async def main():

    async with AzureCliCredential() as credential:

        agent = create_agent(
            credential=credential,
            name="SouthHaltTestAgent",
            instructions=(
                "You are a professional AI contact center "
                "assistant for South Halt Technologies. "
                "Provide concise and accurate responses. "
                "Do not invent company policies."
            )
        )

        response = await agent.run(
            "Introduce yourself and explain your capabilities."
        )

        print("\nAI Agent Response:\n")
        print(response.text)


if __name__ == "__main__":
    asyncio.run(main())