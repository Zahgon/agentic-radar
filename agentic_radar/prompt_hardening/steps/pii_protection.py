from ..pipeline import PromptHardeningStep


class PIIProtectionStep(PromptHardeningStep):
    def harden(self, system_prompt: str) -> str:
        pass
