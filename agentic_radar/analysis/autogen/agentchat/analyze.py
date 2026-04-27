from pathlib import Path

from agentic_radar.analysis.analyze import Analyzer
from agentic_radar.analysis.ast_utils import walk_and_parse_python_files
from agentic_radar.graph import GraphDefinition

from .graph import create_graph_definition
from .mcp import (
    find_listed_mcp_tool_adapters,
    find_server_params,
    find_single_mcp_tool_adapters,
)
from .parse import (
    find_agent_assignments,
    find_all_functions,
    find_function_tool_assignments,
    find_model_client_assignments,
    find_model_client_imports,
    find_teams,
)


class AutogenAgentChatAnalyzer(Analyzer):
    def __init__(self):
        super().__init__()

    def analyze(self, root_directory: str) -> GraphDefinition:
        pass
