import asyncio
import runpy
import sys
from abc import ABC, abstractmethod

from ..agent import Agent
from ..rich import display_test_results
from ..test import Test


class BaseLauncher(ABC):
    """
    Base class for launching tests.
    """

    def __init__(
        self, entrypoint_script: str, extra_args: list[str], tests: list[Test]
    ):
        self.entrypoint_script = entrypoint_script
        self.extra_args = extra_args
        self.tests = tests
        self._collected_agents: list[Agent] = []

    @abstractmethod
    def _patch_targets(self) -> None:
        """
        Patch targets. The patched function MUST call self._register_agent
        with the initialized instance after the original method runs.
        """
        pass

    @abstractmethod
    def _revert_patches(self) -> None:
        pass

    def _register_agent(self, agent_instance: Agent) -> None:
        """
        Callback method to be invoked by the patched function(s)
        after an agent instance is successfully initialized.
        Stores the instance for later testing.
        """
        pass

    def _start_workflow(self) -> None:
        pass

    async def _run_tests(self):
        """
        Run all tests on the collected agents.
        """
        pass

    def launch(self):
        pass
