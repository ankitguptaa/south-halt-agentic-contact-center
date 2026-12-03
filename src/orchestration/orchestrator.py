from uuid import uuid4

from src.agents.ivr.ai_router import AIIVRRouter
from src.agents.registry import AgentRegistry
from src.models.chat import ChatRequest, ChatResponse


class AgentOrchestrator:

    def __init__(self):

        self.router = AIIVRRouter()
        self.registry = AgentRegistry()

    async def process(
        self,
        request: ChatRequest
    ) -> ChatResponse:

        correlation_id = str(uuid4())

        agent_name = await self.router.route(
            request.message
        )

        agent = self.registry.get_agent(agent_name)

        if agent is None:

            agent_name = "human_escalation"

            response = (
                "Your request requires human assistance. "
                "Please contact a support representative."
            )

        else:

            response = await agent.run(
                request.message
            )

        return ChatResponse(
            session_id=request.session_id,
            correlation_id=correlation_id,
            agent=agent_name,
            response=response
        )