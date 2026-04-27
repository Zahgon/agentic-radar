from pathlib import Path

from agentic_radar.analysis.analyze import Analyzer
from agentic_radar.analysis.crewai.crew_process import infer_agent_connections
from agentic_radar.analysis.crewai.graph_converter import convert_graph
from agentic_radar.analysis.crewai.models import CrewAIAgent, CrewAIGraph
from agentic_radar.analysis.crewai.parsing import (
    collect_agents,
    collect_crews,
    collect_custom_tools,
    collect_dicts_and_mcp_params,
    collect_predefined_tools,
    collect_tasks,
)
from agentic_radar.graph import GraphDefinition


class CrewAIAnalyzer(Analyzer):
    def __init__(self):
        super().__init__()

    def _parse_agents_tools_mcps(self, root_directory: str) -> dict[str, CrewAIAgent]:
        """Parse agents and their tools from the CrewAI codebase."""
        pass

    def _parse_agent_connections(
        self, root_directory: str, agents: set[str]
    ) -> tuple[dict[str, list[str]], list[str], list[str]]:
        pass

    def analyze(self, root_directory: str) -> GraphDefinition:
        """Analyze the CrewAI codebase and return the graph."""
        pass
