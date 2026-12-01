from fastapi import FastAPI
from src.models.chat import ChatRequest, ChatResponse
from src.orchestration.orchestrator import AgentOrchestrator

app = FastAPI(
    title="South Halt Agentic Contact Center",
    version="0.1.0",
    description="Multi-agent AI contact center platform"
)


@app.get("/")
def home():
    return {
        "application": "South Halt Agentic Contact Center",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "contact-center-api"
    }

orchestrator = AgentOrchestrator()

@app.post(
    "/api/v1/chat",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):
    return await orchestrator.process(request)