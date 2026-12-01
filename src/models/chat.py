from pydantic import BaseModel, Field
from uuid import uuid4


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    session_id: str = Field(
        default_factory=lambda: str(uuid4())
    )


class ChatResponse(BaseModel):
    session_id: str
    correlation_id: str
    agent: str
    response: str