class IVRRouter:

    def route(self, message: str) -> str:

        message = message.lower()

        routing_rules = {
            "adverse_event": [
                "side effect", "adverse event",
                "reaction", "overdose"
            ],
            "hcp": [
                "sample", "refill", "physician"
            ],
            "gbs": [
                "salary", "payroll", "leave",
                "employee", "hr"
            ],
            "commercial": [
                "sales", "pricing", "commercial"
            ],
            "cdc": [
                "clinical trial", "clinical data"
            ],
            "knowledge": [
                "policy", "document", "information"
            ]
        }

        for agent, keywords in routing_rules.items():
            if any(word in message for word in keywords):
                return agent

        return "human_escalation"