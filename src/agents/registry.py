from src.agents.gbs.agent import GBSAgent
from src.agents.commercial.agent import CommercialAgent
from src.agents.knowledge.agent import KnowledgeAgent
from src.agents.cdc.agent import CDCAgent
from src.agents.hcp.agent import HCPAgent
from src.agents.adverse_event.agent import AdverseEventAgent


class AgentRegistry:

    def __init__(self):

        self.agents = {
            "gbs": GBSAgent(),
            "commercial": CommercialAgent(),
            "knowledge": KnowledgeAgent(),
            "cdc": CDCAgent(),
            "hcp": HCPAgent(),
            "adverse_event": AdverseEventAgent()
        }

    def get_agent(self, agent_name: str):

        return self.agents.get(agent_name)