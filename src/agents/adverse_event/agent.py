class AdverseEventAgent:

    name = "AdverseEventAgent"

    async def run(self, message: str) -> str:

        return (
            "Your message may involve a medication "
            "safety concern. Please contact the "
            "appropriate pharmacovigilance team "
            "for assessment and reporting. "
            "If you are experiencing a medical "
            "emergency, seek immediate medical assistance. "
            "This application has not submitted "
            "an adverse event report."
        )