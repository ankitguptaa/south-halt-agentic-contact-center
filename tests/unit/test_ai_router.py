import asyncio

from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from src.agents.ivr.ai_router import AIIVRRouter


def test_adverse_event_priority():

    router = AIIVRRouter()

    result = asyncio.run(
        router.route("I experienced a side effect")
    )

    assert result == "adverse_event"


def test_ai_disabled(monkeypatch):

    monkeypatch.setattr(
        "src.agents.ivr.ai_router.settings.AI_ENABLED",
        False
    )

    router = AIIVRRouter()

    result = asyncio.run(
        router.route("Check my salary")
    )

    assert result == "gbs"


def test_ai_routing(monkeypatch):

    monkeypatch.setattr(
        "src.agents.ivr.ai_router.settings.AI_ENABLED",
        True
    )

    agent = AsyncMock()

    agent.run.return_value = SimpleNamespace(
        text="gbs"
    )

    with patch(
        "src.agents.ivr.ai_router.create_agent",
        return_value=agent
    ):

        result = asyncio.run(
            AIIVRRouter().route(
                "My compensation is delayed"
            )
        )

    assert result == "gbs"


def test_ai_failure_fallback(monkeypatch):

    monkeypatch.setattr(
        "src.agents.ivr.ai_router.settings.AI_ENABLED",
        True
    )

    with patch(
        "src.agents.ivr.ai_router.create_agent",
        side_effect=RuntimeError("AI unavailable")
    ):

        result = asyncio.run(
            AIIVRRouter().route("Check my salary")
        )

    assert result == "gbs"


def test_invalid_ai_response(monkeypatch):

    monkeypatch.setattr(
        "src.agents.ivr.ai_router.settings.AI_ENABLED",
        True
    )

    agent = AsyncMock()

    agent.run.return_value = SimpleNamespace(
        text="administrator"
    )

    with patch(
        "src.agents.ivr.ai_router.create_agent",
        return_value=agent
    ):

        result = asyncio.run(
            AIIVRRouter().route("Hello")
        )

    assert result == "human_escalation"