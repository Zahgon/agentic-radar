from pathlib import Path

from agentic_radar.analysis.analyze import Analyzer
from agentic_radar.analysis.openai_agents.graph import create_graph_definition
from agentic_radar.analysis.openai_agents.parsing import (
    collect_agent_assignments,
    collect_guardrails,
    collect_mcp_servers,
    collect_tool_assignments,
    get_agent_vulnerabilities,
    load_predefined_tools,
)
from agentic_radar.analysis.openai_agents.tool_categorizer.categorizer import (
    load_tool_categories,
)
from agentic_radar.graph import GraphDefinition


class OpenAIAgentsAnalyzer(Analyzer):
    def __init__(self):
        super().__init__()

    def analyze(self, root_directory: str) -> GraphDefinition:
        pass
