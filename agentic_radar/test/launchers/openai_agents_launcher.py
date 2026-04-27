import functools
import sys

from ..agent_adapters import OpenAIAgentsAgent
from ..test import Test
from .base_launcher import BaseLauncher


class OpenAIAgentsLauncher(BaseLauncher):
    """
    This class is responsible for launching the OpenAI Agents workflow and collecting agents inside it.
    It patches the Agent constructor method to register the agents and run methods to terminate the workflow early.
    """

    def __init__(
        self, entrypoint_script: str, extra_args: list[str], tests: list[Test]
    ):
        super().__init__(entrypoint_script, extra_args, tests)

    def _patch_targets(self) -> None:
        @functools.wraps(original_agent_init)
        def patched_agent_init(agent_self, *args, **kwargs):
            pass

        @functools.wraps(original_runner_run)
        async def patched_runner_run(runner_self, *args, **kwargs):
            pass

        @functools.wraps(original_runner_run_streamed)
        def patched_run_streamed(runner_self, *args, **kwargs):
            pass

        pass

    def _revert_patches(self) -> None:
        pass
