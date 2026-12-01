from uuid import uuid4

from src.agents.ivr.router import IVRRouter
from src.models.chat import ChatRequest, ChatResponse


class AgentOrchestrator:

    def __init__(self):
        self.router = IVRRouter()

    def process(self, request: ChatRequest) -> ChatResponse:

        agent = self.router.route(request.message)

        return ChatResponse(
            session_id=request.session_id,
            correlation_id=str(uuid4()),
            agent=agent,
            response=f"Request routed to {agent}."
        )