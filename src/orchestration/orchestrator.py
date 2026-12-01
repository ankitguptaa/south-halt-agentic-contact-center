from uuid import uuid4

from src.agents.ivr.ai_router import AIIVRRouter
from src.models.chat import ChatRequest, ChatResponse


class AgentOrchestrator:

    def __init__(self):
        self.router = AIIVRRouter()

    async def process(
        self,
        request: ChatRequest
    ) -> ChatResponse:

        correlation_id = str(uuid4())

        agent = await self.router.route(
            request.message
        )

        return ChatResponse(
            session_id=request.session_id,
            correlation_id=correlation_id,
            agent=agent,
            response=f"Request routed to {agent}."
        )