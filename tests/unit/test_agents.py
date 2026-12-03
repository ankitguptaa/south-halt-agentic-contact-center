import asyncio
import pytest

from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from src.agents.registry import AgentRegistry
from src.agents.gbs.agent import GBSAgent
from src.agents.adverse_event.agent import AdverseEventAgent
from src.orchestration.orchestrator import AgentOrchestrator
from src.models.chat import ChatRequest


@pytest.mark.parametrize("agent_name", [
    "gbs",
    "commercial",
    "knowledge",
    "cdc",
    "hcp",
    "adverse_event"
])
def test_agent_registration(agent_name):

    registry = AgentRegistry()

    assert registry.get_agent(agent_name) is not None


def test_unknown_agent():

    registry = AgentRegistry()

    assert registry.get_agent("unknown") is None


def test_adverse_event_response():

    response = asyncio.run(
        AdverseEventAgent().run("Medication side effect")
    )

    assert "pharmacovigilance" in response.lower()
    assert "has not submitted" in response.lower()


def test_ai_disabled(monkeypatch):

    monkeypatch.setattr(
        "src.agents.base_agent.settings.AI_ENABLED",
        False
    )

    response = asyncio.run(
        GBSAgent().run("Check my salary")
    )

    assert "disabled" in response.lower()


def test_gbs_ai_response(monkeypatch):

    monkeypatch.setattr(
        "src.agents.base_agent.settings.AI_ENABLED",
        True
    )

    agent = AsyncMock()

    agent.run.return_value = SimpleNamespace(
        text="Please contact the payroll team."
    )

    with patch(
        "src.agents.base_agent.create_agent",
        return_value=agent
    ):

        response = asyncio.run(
            GBSAgent().run("Check my salary")
        )

    assert response == "Please contact the payroll team."


def test_orchestrator_dispatch():

    orchestrator = AgentOrchestrator()

    orchestrator.router.route = AsyncMock(
        return_value="gbs"
    )

    agent = orchestrator.registry.get_agent("gbs")

    agent.run = AsyncMock(
        return_value="Contact payroll."
    )

    response = asyncio.run(
        orchestrator.process(
            ChatRequest(message="Check my salary")
        )
    )

    assert response.agent == "gbs"
    assert response.response == "Contact payroll."


def test_human_escalation():

    orchestrator = AgentOrchestrator()

    orchestrator.router.route = AsyncMock(
        return_value="human_escalation"
    )

    response = asyncio.run(
        orchestrator.process(
            ChatRequest(message="Human assistance")
        )
    )

    assert response.agent == "human_escalation"
    assert "human assistance" in response.response.lower()