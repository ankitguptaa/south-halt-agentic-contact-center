import pytest

from src.agents.ivr.router import IVRRouter


@pytest.mark.parametrize(
    "message, expected_agent",
    [
        ("Check my salary", "gbs"),
        ("Need a sample refill", "hcp"),
        ("I experienced a side effect", "adverse_event"),
        ("Product pricing", "commercial"),
        ("Clinical trial details", "cdc"),
        ("Company policy", "knowledge"),
        ("Hello", "human_escalation")
    ]
)
def test_agent_routing(message, expected_agent):
    router = IVRRouter()

    assert router.route(message) == expected_agent