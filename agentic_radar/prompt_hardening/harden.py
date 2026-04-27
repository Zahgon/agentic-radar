from agentic_radar.graph import Agent

from .pipeline import PromptHardeningPipeline


def harden_agent_prompts(
    agents: list[Agent], pipeline: PromptHardeningPipeline
) -> dict[str, str]:
    """Harden the system prompts of the agents.

    Args:
        agents (list[Agent]): List of agents with system prompts to harden.
        pipeline (PromptHardeningPipeline): The pipeline to use for hardening prompts.

    Returns:
        dict[str, str]: Dictionary mapping agent names to their hardened system prompts.
    """
    pass
